"""Joining Sherdog ids to canonical fighters: conservative, then evidence-led."""
from __future__ import annotations

import pandas as pd

from loaders.crossorg_identity import (
    align_identities,
    apply_identity_map,
    build_identity_map,
    resolve_by_bout_evidence,
    resolve_collisions,
    sherdog_names,
    summary,
)

CORE = ["Jacare Souza", "Fedor Emelianenko", "Anderson Silva", "Mauricio Rua"]


def _bouts(rows: list[tuple[str, str, str, str, str]]) -> pd.DataFrame:
    return pd.DataFrame(rows, columns=["fighter_a_id", "fighter_a",
                                       "fighter_b_id", "fighter_b", "event_date"])


# Exact key joins and an unknown keeps its own identity.
def test_exact_key():
    bouts = _bouts([
        ("1500", "Fedor Emelianenko", "999", "Martin Lazarov", "2000-05-21"),
    ])
    identity = build_identity_map(bouts, CORE, overrides={})
    by_id = identity.set_index("sherdog_id")
    assert by_id.loc["1500", "canonical_name"] == "Fedor Emelianenko"
    assert by_id.loc["1500", "join_method"] == "name_key"
    # Not in the UFC set: still rated, just not asserted to be someone else.
    assert by_id.loc["999", "canonical_name"] == "Martin Lazarov"
    assert by_id.loc["999", "join_method"] == "unjoined"


# A ring name joins only through a verified override.
def test_ring_override():
    bouts = _bouts([("7448", "Ronaldo Souza", "1500", "Fedor Emelianenko", "2006-12-17")])

    without = build_identity_map(bouts, CORE, overrides={})
    assert without.set_index("sherdog_id").loc["7448", "join_method"] == "unjoined"

    with_override = build_identity_map(
        bouts, CORE, overrides={"ronaldosouza": "Jacare Souza"}
    )
    row = with_override.set_index("sherdog_id").loc["7448"]
    assert row["canonical_name"] == "Jacare Souza"
    assert row["join_method"] == "override"


# An id override beats an unrelated exact namesake.
def test_id_override():
    bouts = _bouts([
        ("true", "Christopher Mario Beal", "500", "Chris Kelades", "2015-08-23"),
        ("other", "Chris Beal", "501", "Regional Guy", "2018-01-01"),
    ])
    identity = build_identity_map(
        bouts,
        ["Chris Beal", "Chris Kelades"],
        overrides={"sherdog:true": "Chris Beal"},
    ).set_index("sherdog_id")

    assert identity.loc["true", "canonical_name"] == "Chris Beal"
    assert identity.loc["true", "join_method"] == "override_id"
    assert identity.loc["other", "join_method"] == "collision_disambiguated"
    assert identity.loc["other", "canonical_name"] == "Chris Beal (sherdog:other)"


# Disambiguated source id is carried onto the matching ufc row.
def test_source_id():
    ufc = pd.DataFrame([
        {
            "fighter_a": "Bruno Silva",
            "fighter_b": "Joshua Van",
            "winner": "Joshua Van",
            "loser": "Bruno Silva",
            "event_date": "2025-06-07",
        }
    ])
    sherdog = pd.DataFrame([
        {
            "fighter_a": "Bruno Silva (sherdog:118601)",
            "fighter_b": "Joshua Van",
            "winner": "Joshua Van",
            "loser": "Bruno Silva (sherdog:118601)",
            "event_date": "2025-06-07",
        }
    ])

    got = align_identities(ufc, sherdog).iloc[0]

    assert got["fighter_a"] == "Bruno Silva (sherdog:118601)"
    assert got["loser"] == "Bruno Silva (sherdog:118601)"


# Verified alias is carried by a unique date and opponent anchor.
def test_alias_anchor():
    ufc = pd.DataFrame([{
        "fighter_a": "Rafael Cerquiera", "fighter_b": "Ibo Aslan",
        "winner": "Ibo Aslan", "loser": "Rafael Cerquiera",
        "event_date": "2024-10-26",
    }])
    sherdog = pd.DataFrame([{
        "fighter_a": "Rafael Cerqueira", "fighter_b": "Ibo Aslan",
        "winner": "Ibo Aslan", "loser": "Rafael Cerqueira",
        "event_date": "2024-10-26",
    }])

    got = align_identities(ufc, sherdog).iloc[0]

    assert got["fighter_a"] == "Rafael Cerqueira"
    assert got["loser"] == "Rafael Cerqueira"


# Same day tournament anchor abstains.
def test_same_day():
    ufc = pd.DataFrame([
        {"fighter_a": "Ken Shamrock", "fighter_b": "Felix Lee Mitchell",
         "event_date": "1994-09-09"},
        {"fighter_a": "Ken Shamrock", "fighter_b": "Christophe Leninger",
         "event_date": "1994-09-09"},
    ])
    sherdog = pd.DataFrame([
        {"fighter_a": "Ken Shamrock", "fighter_b": "Felix Mitchell",
         "event_date": "1994-09-09"},
        {"fighter_a": "Ken Shamrock", "fighter_b": "Christophe Leninger",
         "event_date": "1994-09-09"},
    ])

    got = align_identities(ufc, sherdog)

    assert list(got["fighter_b"]) == ["Felix Lee Mitchell", "Christophe Leninger"]


# Two ids claiming one name are both refused.
def test_name_collision():
    """Sherdog carries two Anderson Silvas; a name cannot tell them apart."""
    bouts = _bouts([
        ("1356", "Anderson Silva", "1500", "Fedor Emelianenko", "2006-10-21"),
        ("133403", "Anderson Silva", "1500", "Fedor Emelianenko", "2011-01-01"),
    ])
    identity = build_identity_map(bouts, CORE, overrides={})
    both = identity[identity["sherdog_id"].isin(["1356", "133403"])]
    assert set(both["join_method"]) == {"collision"}
    assert "Anderson Silva" not in set(
        identity.loc[identity["join_method"].eq("name_key"), "canonical_name"]
    )


# The contested name goes to the id whose dates match the ufc record.
def test_contested_name():
    bouts = _bouts([
        ("1356", "Anderson Silva", "500", "Rich Franklin", "2006-10-14"),
        ("1356", "Anderson Silva", "501", "Dan Henderson", "2008-03-01"),
        ("133403", "Anderson Silva", "502", "Regional Guy", "2015-06-06"),
    ])
    canonical = pd.DataFrame([
        {"fighter_a": "Anderson Silva", "fighter_b": "Rich Franklin",
         "event_date": "2006-10-14"},
        {"fighter_a": "Dan Henderson", "fighter_b": "Anderson Silva",
         "event_date": "2008-03-01"},
    ])
    identity = build_identity_map(bouts, CORE, overrides={})
    resolved = resolve_collisions(identity, bouts, canonical).set_index("sherdog_id")

    assert resolved.loc["1356", "canonical_name"] == "Anderson Silva"
    assert resolved.loc["1356", "join_method"] == "collision_resolved"
    # The namesake is left alone rather than merged in.
    assert resolved.loc["133403", "canonical_name"] != "Anderson Silva"


# One matching date is not enough to award a name.
def test_one_date():
    bouts = _bouts([
        ("1356", "Anderson Silva", "500", "Rich Franklin", "2006-10-14"),
        ("133403", "Anderson Silva", "502", "Regional Guy", "2015-06-06"),
    ])
    canonical = pd.DataFrame([
        {"fighter_a": "Anderson Silva", "fighter_b": "Rich Franklin",
         "event_date": "2006-10-14"},
    ])
    identity = build_identity_map(bouts, CORE, overrides={})
    resolved = resolve_collisions(identity, bouts, canonical)
    assert "collision_resolved" not in set(resolved["join_method"])


# Names and summary survive spelling variants.
def test_spelling_variants():
    bouts = _bouts([
        ("1500", "Fedor Emelianenko", "999", "Martin Lazarov", "2000-05-21"),
        ("1500", "Fedor  Emelianenko", "998", "Kerry Schall", "2001-04-20"),
    ])
    assert sherdog_names(bouts).loc["1500"] in {"Fedor Emelianenko", "Fedor  Emelianenko"}
    identity = build_identity_map(bouts, CORE, overrides={})
    joined = apply_identity_map(bouts, identity)
    assert len(joined) == 2
    assert summary(identity)["fighters"] == 3


# Unjoined namesakes do not collapse into one fighter.
def test_separate_namesakes():
    """Two regional fighters sharing a name are two fighters, not one."""
    bouts = _bouts([
        ("111", "Joao Silva", "999", "Someone", "2010-01-01"),
        ("222", "Joao Silva", "998", "Someone Else", "2014-01-01"),
        ("333", "Unique Person", "997", "Third", "2012-01-01"),
    ])
    identity = build_identity_map(bouts, CORE, overrides={}).set_index("sherdog_id")
    assert identity.loc["111", "canonical_name"] != identity.loc["222", "canonical_name"]
    assert "sherdog:111" in identity.loc["111", "canonical_name"]
    # A name nobody else claims is left readable.
    assert identity.loc["333", "canonical_name"] == "Unique Person"


# Bout evidence joins a ring name no name rule could reach.
def test_ring_name_by_bout():
    """Patchy Mix: 'Patrick Mix' on Sherdog, 'Patchy Mix' in the canonical set."""
    bouts = _bouts([
        ("161007", "Patrick Mix", "700", "Kyoji Horiguchi", "2022-04-23"),
        ("161007", "Patrick Mix", "701", "Sergio Pettis", "2023-11-17"),
        # His fighter page carries his UFC bouts too -- that is the evidence.
        ("161007", "Patrick Mix", "702", "Mario Bautista", "2025-06-07"),
        ("161007", "Patrick Mix", "703", "Jakub Wiklacz", "2025-10-04"),
    ])
    canonical = pd.DataFrame([
        {"fighter_a": "Patchy Mix", "fighter_b": "Mario Bautista",
         "event_date": "2025-06-07"},
        {"fighter_a": "Jakub Wiklacz", "fighter_b": "Patchy Mix",
         "event_date": "2025-10-04"},
    ])
    identity = build_identity_map(bouts, CORE + ["Patchy Mix"], overrides={})
    assert identity.set_index("sherdog_id").loc["161007", "join_method"] == "unjoined"

    resolved = resolve_by_bout_evidence(identity, bouts, canonical).set_index("sherdog_id")
    assert resolved.loc["161007", "canonical_name"] == "Patchy Mix"
    assert resolved.loc["161007", "join_method"] == "bout_evidence"


# Bout evidence does not merge brothers.
def test_distinct_brothers():
    """Murilo Rua shares no bout with Mauricio Rua, so nothing joins."""
    bouts = _bouts([
        ("5707", "Murilo Rua", "800", "Some Opponent", "2005-01-01"),
        ("5707", "Murilo Rua", "801", "Another Opponent", "2006-01-01"),
    ])
    canonical = pd.DataFrame([
        {"fighter_a": "Mauricio Rua", "fighter_b": "Forrest Griffin",
         "event_date": "2007-09-22"},
        {"fighter_a": "Mauricio Rua", "fighter_b": "Chuck Liddell",
         "event_date": "2009-04-18"},
    ])
    identity = build_identity_map(bouts, CORE, overrides={})
    resolved = resolve_by_bout_evidence(identity, bouts, canonical)
    assert "bout_evidence" not in set(resolved["join_method"])


# One shared bout is not enough and a tie abstains.
def test_shared_bout():
    bouts = _bouts([("900", "Ambiguous Guy", "901", "Shared Opponent", "2020-01-01")])
    canonical = pd.DataFrame([
        {"fighter_a": "Fighter One", "fighter_b": "Shared Opponent",
         "event_date": "2020-01-01"},
        {"fighter_a": "Fighter Two", "fighter_b": "Shared Opponent",
         "event_date": "2020-01-01"},
    ])
    identity = build_identity_map(bouts, ["Fighter One", "Fighter Two"], overrides={})
    resolved = resolve_by_bout_evidence(identity, bouts, canonical)
    assert "bout_evidence" not in set(resolved["join_method"])


# Bout evidence tolerates the one day date drift.
def test_one_day_drift():
    bouts = _bouts([
        ("161007", "Patrick Mix", "702", "Mario Bautista", "2025-06-08"),
        ("161007", "Patrick Mix", "703", "Jakub Wiklacz", "2025-10-05"),
    ])
    canonical = pd.DataFrame([
        {"fighter_a": "Patchy Mix", "fighter_b": "Mario Bautista",
         "event_date": "2025-06-07"},
        {"fighter_a": "Patchy Mix", "fighter_b": "Jakub Wiklacz",
         "event_date": "2025-10-04"},
    ])
    identity = build_identity_map(bouts, ["Patchy Mix"], overrides={})
    resolved = resolve_by_bout_evidence(identity, bouts, canonical).set_index("sherdog_id")
    assert resolved.loc["161007", "canonical_name"] == "Patchy Mix"
