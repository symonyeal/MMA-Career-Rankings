"""The coverage gate must fail on the corpus shape that broke the top 100.

Two fighters with identical UFC records, one of whom passed through a crawled
promotion and therefore has their pre-UFC regional record in the corpus while
the other does not. The gate measures rows incorporated, not merely pages
cached, because a cached but unmerged page still leaves the rated record short.
"""

# C : canonical UFC fight table
# M : staged majors fight table
# ID : Sherdog-ID identity table
# R : computed coverage rows

from __future__ import annotations

import pandas as pd
import pytest

from loaders.career_coverage import (
    cached_page_ids,
    coverage_rows,
    coverage_summary,
    incorporated_page_ids,
    is_coverage_symmetric,
    record_incorporated_page_ids,
)
from loaders.page_cache import open_cache
from loaders.career_coverage import require_coverage
from build_sherdog_careers import coverage_table


def _ufc_bouts(names: list[str], per_fighter: int = 5) -> pd.DataFrame:
    rows = []
    for name in names:
        for i in range(per_fighter):
            rows.append({
                "fighter_a": name,
                "fighter_b": f"{name} opponent {i}",
                "event_date": pd.Timestamp("2020-01-01") + pd.Timedelta(days=90 * i),
            })
    return pd.DataFrame(rows)


def _regional_bouts(name: str, count: int) -> pd.DataFrame:
    return pd.DataFrame([
        {
            "fighter_a": name,
            "fighter_b": f"{name} regional {i}",
            "event_date": pd.Timestamp("2016-01-01") + pd.Timedelta(days=60 * i),
        }
        for i in range(count)
    ])


# Asymmetric coverage is reported and fails the gate.
def test_asymmetric_coverage():
    canonical = _ufc_bouts(["Covered", "Truncated"])
    corpus = pd.concat([canonical, _regional_bouts("Covered", 12)], ignore_index=True)

    rows = coverage_rows(
        canonical,
        corpus,
        sherdog_ids={"Covered": "1", "Truncated": "2"},
        merged_ids={"1"},
    )
    by_fighter = rows.set_index("fighter")
    assert by_fighter.loc["Covered", "pre_ufc_bouts"] == 12
    assert by_fighter.loc["Truncated", "pre_ufc_bouts"] == 0
    assert bool(by_fighter.loc["Covered", "whole_career_merged"]) is True
    assert bool(by_fighter.loc["Truncated", "whole_career_merged"]) is False

    summary = coverage_summary(rows, min_ufc_bouts=3)
    assert summary["eligible"] == 2
    assert summary["whole_career_share"] == 0.5
    assert summary["pre_ufc_bouts_gap"] == 12.0
    assert not is_coverage_symmetric(summary)


# Symmetric coverage passes the gate.
def test_symmetric_coverage():
    canonical = _ufc_bouts(["Covered", "AlsoCovered"])
    corpus = pd.concat(
        [canonical, _regional_bouts("Covered", 12), _regional_bouts("AlsoCovered", 9)],
        ignore_index=True,
    )
    rows = coverage_rows(
        canonical,
        corpus,
        sherdog_ids={"Covered": "1", "AlsoCovered": "2"},
        merged_ids={"1", "2"},
    )
    summary = coverage_summary(rows, min_ufc_bouts=3)
    assert summary["whole_career_share"] == 1.0
    # With one rule there is no second group, so the statistic has nothing to
    # measure -- which is the point, not a coincidence.
    assert summary["pre_ufc_bouts_gap"] == 0.0
    assert is_coverage_symmetric(summary)


# Fighters below the ufc floor do not decide the gate.
def test_ufc_floor():
    canonical = pd.concat(
        [_ufc_bouts(["Ranked"], per_fighter=5), _ufc_bouts(["Debutant"], per_fighter=1)],
        ignore_index=True,
    )
    corpus = pd.concat([canonical, _regional_bouts("Ranked", 10)], ignore_index=True)
    rows = coverage_rows(
        canonical,
        corpus,
        sherdog_ids={"Ranked": "1", "Debutant": "2"},
        merged_ids={"1"},
    )
    summary = coverage_summary(rows, min_ufc_bouts=3)
    assert summary["eligible"] == 1
    assert is_coverage_symmetric(summary)


# A source id conflict fails even below the career floor.
def test_id_conflict():
    canonical = _ufc_bouts(["Split fragment"], per_fighter=1)
    rows = coverage_rows(
        canonical,
        canonical,
        identity_conflicts={"Split fragment"},
    )

    summary = coverage_summary(rows, min_ufc_bouts=3)

    assert summary["eligible"] == 0
    assert summary["identity_conflicts"] == 1
    assert not is_coverage_symmetric(summary)


# Crawl staging identity parity.
def test_crawl_parity():
    C = pd.DataFrame([
        {"fighter_a": "Joseph Duffy", "fighter_b": "Dustin Poirier",
         "event_date": "2016-01-02"},
        {"fighter_a": "Joseph Duffy", "fighter_b": "Ivan Jorge",
         "event_date": "2015-07-18"},
        {"fighter_a": "Joseph Duffy", "fighter_b": "Mitch Clarke",
         "event_date": "2016-07-07"},
    ])
    M = C.copy()
    M["fighter_a"] = "Joe Duffy"
    ID = pd.DataFrame([{
        "sherdog_id": "17052",
        "canonical_name": "Joe Duffy",
        "join_method": "override_id",
    }])

    R = coverage_table(C, M, ID, set())

    r = R.loc[R["fighter"].eq("Joe Duffy")].iloc[0]
    assert r["ufc_bouts"] == 3
    assert r["sherdog_id"] == "17052"
    assert "Joseph Duffy" not in set(R["fighter"])


# Missing extension reports no careers merged rather than raising.
def test_missing_extension():
    canonical = _ufc_bouts(["Covered"])
    rows = coverage_rows(canonical, canonical)
    assert not rows["whole_career_merged"].any()
    summary = coverage_summary(rows, min_ufc_bouts=3)
    assert summary["eligible"] == 1  # the five one-bout opponents are below the floor
    assert summary["whole_career_share"] == 0.0
    assert not is_coverage_symmetric(summary)


# Cached page ids reads the shared store.
def test_cached_page_ids(tmp_path):
    cache = open_cache(tmp_path)
    cache.put("fighters", "17", "fighter page")
    cache.put("events", "23", "event page")
    cache.close()

    assert cached_page_ids(tmp_path) == {"17"}


# Manifest covers a page with only duplicate rows.
def test_duplicate_rows(tmp_path):
    event_bouts = pd.DataFrame(
        {"fighter_a_id": ["17"], "source": ["event_page"]}
    )
    assert incorporated_page_ids(tmp_path, event_bouts) == set()

    record_incorporated_page_ids(tmp_path, {"17"})

    assert incorporated_page_ids(tmp_path, event_bouts) == {"17"}


# Majors rating requires a passing coverage audit.
def test_majors_audit(tmp_path):
    with pytest.raises(ValueError, match="requires a career-coverage audit"):
        require_coverage(tmp_path, "majors")

    pd.DataFrame(
        {
            "fighter": ["Covered", "Truncated"],
            "ufc_bouts": [5, 5],
            "corpus_bouts": [17, 5],
            "pre_ufc_bouts": [12, 0],
            "sherdog_id": ["1", "2"],
            "whole_career_merged": [True, False],
            "identity_conflict": [False, False],
        }
    ).to_parquet(tmp_path / "career_coverage.parquet", index=False)

    with pytest.raises(ValueError, match="asymmetric whole-career coverage"):
        require_coverage(tmp_path, "majors")
    assert require_coverage(tmp_path, "ufc")["symmetric"] is False


# Legacy page only audit cannot certify a majors run.
def test_legacy_audit(tmp_path):
    pd.DataFrame(
        {
            "fighter": ["Cached"],
            "ufc_bouts": [5],
            "corpus_bouts": [5],
            "pre_ufc_bouts": [0],
            "sherdog_id": ["1"],
            "career_page_read": [True],
        }
    ).to_parquet(tmp_path / "career_coverage.parquet", index=False)

    with pytest.raises(ValueError, match="predates the merged-row audit"):
        require_coverage(tmp_path, "majors")
