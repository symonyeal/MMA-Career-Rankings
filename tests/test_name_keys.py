"""Name keys through the Rust rules, and the vectorized fingerprint against the row-by-row one."""
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

import project_helpers as ph

# ref_fingerprint : the row-by-row fingerprint the vectorized one is held to

NAMES = [
    "Jon Jones", "  JON   JONES ", "José Aldo", "Bruno Silva (sherdog:118601)", "ﬁ ligature", "ｆｕｌｌｗｉｄｔｈ",
    "名前 テスト", "\u200b", "e\u0301", "tab\tname", "line\nbreak", "", " ", None, float("nan"), pd.NA, 0, 1.5, [],
    np.str_("Jon Jones"),
]


def ref_key(name, *, compact=False):
    return ph.normalize_name_key(name, compact=compact)


# Every value gets a str key; a non-string gets "".
@pytest.mark.parametrize("compact", [False, True])
def test_name_key_types(compact):
    for n in NAMES:
        k = ph.normalize_name_key(n, compact=compact)
        assert type(k) is str and (k == "" or isinstance(n, str)), (n, k)
    assert ph.normalize_name_key(np.str_("Jon Jones")) == ph.normalize_name_key("Jon Jones") == "jon jones"


def ref_fingerprint(frame):
    dates = pd.to_datetime(frame["event_date"], errors="coerce").dt.strftime("%Y%m%d").fillna("")
    pairs = [
        "::".join(sorted([ref_key(a, compact=True), ref_key(b, compact=True)]))
        for a, b in zip(frame["fighter_a"], frame["fighter_b"])
    ]
    return dates + "::" + pd.Series(pairs, index=frame.index)


# Compact name keys maps missing to empty.
def test_compact_missing_keys():
    s = pd.Series(["José  Aldo", None, "o'malley", np.nan, "José  Aldo", ""])
    assert ph.compact_name_keys(s) == [ref_key(v, compact=True) for v in s]
    assert ph.compact_name_keys(s.astype(object)) == ph.compact_name_keys(s)
    assert ph.compact_name_keys(pd.Series([], dtype=object)) == []


def frames():
    d = pd.to_datetime(["2020-01-02", "2020-01-02", "1999-12-31", None, "2020-01-03"])
    yield pd.DataFrame({"event_date": d, "fighter_a": ["B b", "a.b", None, "x", "Zed"],
                        "fighter_b": ["a b", "A-B", "y", np.nan, "Zed"]})
    yield pd.DataFrame({"event_date": ["2020-01-02", "bad", None], "fighter_a": ["a", None, "é"],
                        "fighter_b": ["b", "c", "e"]}, index=[7, 7, 3])
    yield pd.DataFrame({"event_date": [pd.NaT, pd.NaT], "fighter_a": ["a", "b"], "fighter_b": ["c", None]})
    # Year 900 is outside pandas 2's default nanosecond range.
    early = pd.Series(["0900-01-02", "2262-01-01"], dtype="datetime64[us]")
    yield pd.DataFrame({"event_date": early, "fighter_a": ["a", "b"], "fighter_b": ["c", "d"]})
    yield pd.DataFrame({"event_date": pd.to_datetime(["2020-01-02 23:00", None]).tz_localize("UTC"),
                        "fighter_a": ["a", "b"], "fighter_b": ["c", "d"]})
    yield pd.DataFrame({"event_date": pd.Series([], dtype="datetime64[us]"), "fighter_a": pd.Series([], dtype=str),
                        "fighter_b": pd.Series([], dtype=str)})


# Fingerprint equals reference.
@pytest.mark.parametrize("k", range(6))
def test_reference_fingerprint(k):
    f = list(frames())[k]
    if f.empty:  # pandas < 3.1 raises TypeError on str + empty object column; 3.1 returns an empty str Series
        try:
            ref_fingerprint(f)
        except TypeError:
            with pytest.raises(TypeError):
                ph.bout_fingerprint(f)
            return
    got, want = ph.bout_fingerprint(f), ref_fingerprint(f)
    assert got.dtype == want.dtype and got.name == want.name
    assert got.index.equals(want.index) and got.tolist() == want.tolist()
    assert got.equals(want)
