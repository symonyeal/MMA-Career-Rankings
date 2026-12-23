"""Phase A tests: odds conversions and pandas enrichment.

Covers `loaders/odds_loader.py` only. The empirical-distribution and
weight-assignment math is exercised in `test_odds_adjustment.py`.
"""
from __future__ import annotations


import pandas as pd
import pytest

from loaders.odds import american_to_decimal, american_to_implied, decimal_to_implied
from loaders.odds_loader import (
    ENRICHED_ODDS_COLUMNS, RAW_ODDS_COLUMNS, compute_implied_probs,
)


# ---------------------------------------------------------------------------
# American odds

# American plus 200 is one third.
def test_american_plus_200():
    # +200 underdog -> 100 / (200 + 100) = 1/3
    assert american_to_implied(200) == pytest.approx(1.0 / 3.0)


# American minus 200 is two thirds.
def test_american_minus_200():
    # -200 favorite -> 200 / (200 + 100) = 2/3
    assert american_to_implied(-200) == pytest.approx(2.0 / 3.0)


# American minus 110 is near coin flip.
def test_american_minus_110():
    # The classic juiced line: both sides at -110 imply 0.524 each.
    p = american_to_implied(-110)
    assert p == pytest.approx(110.0 / 210.0)
    assert 0.52 < p < 0.53


# American invalid inputs return none.
def test_invalid_american_odds():
    assert american_to_implied(None) is None
    assert american_to_implied(0) is None
    assert american_to_implied(float("nan")) is None
    assert american_to_implied("not a number") is None


# American to decimal round trips through implied.
def test_american_to_decimal():
    # +200 -> decimal 3.0 -> implied 1/3.
    assert american_to_decimal(200) == pytest.approx(3.0)
    # -200 -> decimal 1.5 -> implied 2/3.
    assert american_to_decimal(-200) == pytest.approx(1.5)


# ---------------------------------------------------------------------------
# Decimal odds

# Decimal two is fifty percent.
def test_decimal_two():
    assert decimal_to_implied(2.0) == pytest.approx(0.5)


# Decimal one point five is two thirds.
def test_decimal_1_5():
    assert decimal_to_implied(1.5) == pytest.approx(2.0 / 3.0)


# Decimal invalid inputs return none.
def test_invalid_decimal_odds():
    assert decimal_to_implied(None) is None
    assert decimal_to_implied(1.0) is None       # 1.0 means no payout
    assert decimal_to_implied(0.5) is None       # nonsense
    assert decimal_to_implied(float("nan")) is None


# ---------------------------------------------------------------------------
# Vig removal


# ---------------------------------------------------------------------------
# DataFrame enrichment

def _sample_raw_odds() -> pd.DataFrame:
    """A small synthetic raw-odds frame covering each branch."""
    return pd.DataFrame([
        # 1. Clean American line, A is heavy favorite.
        {
            "fight_url": "u/fav-a", "event_date": "2024-01-01", "event_name": "E1",
            "fighter_a": "Alice", "fighter_b": "Bob",
            "odds_source": "fixture",
            "odds_fighter_a": "Alice", "odds_fighter_b": "Bob",
            "american_odds_a": -500, "american_odds_b": 400,
            "decimal_odds_a": None, "decimal_odds_b": None,
        },
        # 2. Decimal-only line, B is favorite.
        {
            "fight_url": "u/dec-b", "event_date": "2024-01-01", "event_name": "E1",
            "fighter_a": "Carol", "fighter_b": "Dan",
            "odds_source": "fixture",
            "odds_fighter_a": "Carol", "odds_fighter_b": "Dan",
            "american_odds_a": None, "american_odds_b": None,
            "decimal_odds_a": 3.0, "decimal_odds_b": 1.5,
        },
        # 3. Coin flip -110 / -110.
        {
            "fight_url": "u/flip", "event_date": "2024-02-01", "event_name": "E2",
            "fighter_a": "Eve", "fighter_b": "Frank",
            "odds_source": "fixture",
            "odds_fighter_a": "Eve", "odds_fighter_b": "Frank",
            "american_odds_a": -110, "american_odds_b": -110,
            "decimal_odds_a": None, "decimal_odds_b": None,
        },
        # 4. Missing side B -- should produce one_side_missing.
        {
            "fight_url": "u/missing-b", "event_date": "2024-03-01", "event_name": "E3",
            "fighter_a": "Gina", "fighter_b": "Hank",
            "odds_source": "fixture",
            "odds_fighter_a": "Gina", "odds_fighter_b": "Hank",
            "american_odds_a": -150, "american_odds_b": None,
            "decimal_odds_a": None, "decimal_odds_b": None,
        },
    ])


# Compute implied probs adds expected columns.
def test_implied_adds_columns():
    df = compute_implied_probs(_sample_raw_odds())
    for col in ENRICHED_ODDS_COLUMNS:
        assert col in df.columns


# Compute implied probs identifies american favorite.
def test_american_favorite():
    df = compute_implied_probs(_sample_raw_odds()).set_index("fight_url")
    row = df.loc["u/fav-a"]
    assert row["market_favorite"] == "Alice"
    assert row["market_underdog"] == "Bob"
    assert row["market_favorite_prob"] > row["market_underdog_prob"]
    # no-vig pair sums to 1.0
    assert row["implied_prob_a_no_vig"] + row["implied_prob_b_no_vig"] == pytest.approx(1.0)
    assert row["odds_data_quality"] == "ok"


# Compute implied probs identifies decimal favorite.
def test_decimal_favorite():
    df = compute_implied_probs(_sample_raw_odds()).set_index("fight_url")
    row = df.loc["u/dec-b"]
    # decimal 1.5 = implied 0.667 = favorite; 3.0 = 0.333 = underdog
    assert row["market_favorite"] == "Dan"
    assert row["market_underdog"] == "Carol"
    assert row["odds_data_quality"] == "ok"


# Compute implied probs coinflip has no favorite.
def test_even_odds():
    df = compute_implied_probs(_sample_raw_odds()).set_index("fight_url")
    row = df.loc["u/flip"]
    # exact -110/-110 -> exact 0.5/0.5 after no-vig -> no defined favorite
    assert pd.isna(row["market_favorite"])
    assert pd.isna(row["market_underdog"])
    assert row["implied_prob_a_no_vig"] == pytest.approx(0.5)
    assert row["implied_prob_b_no_vig"] == pytest.approx(0.5)
    assert row["odds_data_quality"] == "ok"


# Compute implied probs flags one side missing.
def test_one_side_missing():
    df = compute_implied_probs(_sample_raw_odds()).set_index("fight_url")
    row = df.loc["u/missing-b"]
    assert row["odds_data_quality"] == "one_side_missing"
    assert pd.isna(row["market_favorite"])
    # raw prob for A is still computed
    assert row["implied_prob_a_raw"] == pytest.approx(american_to_implied(-150))
    # no-vig is undefined when one side is missing
    assert pd.isna(row["implied_prob_a_no_vig"])


# Compute implied probs on empty frame returns enriched schema.
def test_empty_enriched_schema():
    raw = pd.DataFrame({c: pd.Series(dtype="object") for c in RAW_ODDS_COLUMNS})
    out = compute_implied_probs(raw)
    for col in ENRICHED_ODDS_COLUMNS:
        assert col in out.columns
    assert len(out) == 0


# ---------------------------------------------------------------------------
# Snapshot I/O

