"""Small shared helpers used across loaders, database, and analysis."""
from __future__ import annotations

import json
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent


def project_path(path: Path) -> str:
    """Repository-relative POSIX path, or an absolute path for an external input."""
    path = Path(path).resolve()
    return (path.relative_to(PROJECT_ROOT) if path.is_relative_to(PROJECT_ROOT) else path).as_posix()

R: list[subprocess.Popen] = []


def rule(*query):
    """The answer of the Rust rules (src/rules.rs) to one query; `mma rules` starts at the first and serves the rest."""
    if not R:
        R.append(subprocess.Popen(
            ["cargo", "run", "--release", "--quiet", "--", "rules"], cwd=PROJECT_ROOT,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8",
        ))
    p = R[0]
    p.stdin.write(json.dumps(query) + "\n")
    p.stdin.flush()
    line = p.stdout.readline()
    if not line:
        raise RuntimeError(f"mma rules exited with status {p.wait()}")
    return json.loads(line)


@lru_cache(maxsize=1 << 21)
def _name_key(name: str, compact: bool) -> str:
    return rule("k", name, compact)


def normalize_name_key(name: str | None, *, compact: bool = False) -> str:
    """Alias-applied join key of a name (src/names.rs); ``compact`` keeps alphanumerics only; "" for a non-string."""
    return _name_key(str(name), bool(compact)) if isinstance(name, str) else ""


@lru_cache(maxsize=1 << 18)
def _organization(label: str, day: float | None) -> str:
    return rule("o", label, day)


def organization(label: str | None, event_date=None) -> str:
    """Canonical organisation of a label on a day under the committed rules (src/orgs.rs), or "Unknown"."""
    when = pd.to_datetime(event_date, errors="coerce")
    return _organization(str(label or ""), None if pd.isna(when) else when.value / 86_400e9)


def compact_name_keys(names: pd.Series) -> list[str]:
    """``normalize_name_key(n, compact=True)`` per element, computed once per distinct name.

    Factorizing first matters: iterating an Arrow-backed string column costs more than the key itself.
    Missing values get code -1, which indexes the trailing ``""``, as ``normalize_name_key(NaN)`` does.
    """
    codes, uniq = pd.factorize(names)
    k = np.array([normalize_name_key(n, compact=True) for n in uniq] + [""], dtype=object)
    return k[codes].tolist()


def bout_fingerprint(frame: pd.DataFrame) -> pd.Series:
    """``YYYYMMDD::<name>::<name>`` per bout, order-independent.

    The one identity a bout has across sources: UFCStats, Sherdog and
    FightMatrix agree on who fought whom on what day and on nothing else --
    not the URL, not the event name, not the spelling of the method. Two rows
    sharing a fingerprint are the same bout and must not both update a rating.
    """
    dates = pd.to_datetime(frame["event_date"], errors="coerce")
    codes, uniq = pd.factorize(dates)  # a card's bouts share one date: format each distinct date once
    if len(uniq):
        s = np.array(list(pd.Series(uniq).dt.strftime("%Y%m%d")) + [np.nan], dtype=object)
        dates = pd.Series(s[codes].tolist(), index=frame.index).fillna("")
    else:  # all-NaT or empty: the list route would infer object, not str, dtype
        dates = dates.dt.strftime("%Y%m%d").fillna("")
    pairs = [
        f"{x}::{y}" if x <= y else f"{y}::{x}"
        for x, y in zip(compact_name_keys(frame["fighter_a"]), compact_name_keys(frame["fighter_b"]))
    ]
    return dates + "::" + pd.Series(pairs, index=frame.index)


def date_range(df: pd.DataFrame) -> tuple[str | None, str | None]:
    """Return the first usable min/max date range from a snapshot table."""
    for col in ("event_date", "last_event_date", "last_event_date_method", "dob"):
        if col not in df.columns:
            continue
        dates = pd.to_datetime(df[col], errors="coerce").dropna()
        if not dates.empty:
            return str(dates.min().date()), str(dates.max().date())
    return None, None


def map_distinct(values: pd.Series, f) -> pd.Series:
    """``values.map(f)`` calling ``f`` once per distinct value (NaN included), same dtype inference as ``map``.

    The distinct values are the first occurrences themselves, not ``factorize``'s uniques, which turn every NA into
    NaN. The difference is visible: a string-dtype column turns the ``None`` that ``_winner_key`` returns into NaN,
    which the ``if value`` test in ``_result_key`` then reads as a winner, while an object column keeps ``None``.
    """
    codes, _ = pd.factorize(values, use_na_sentinel=False)
    first = np.unique(codes, return_index=True)[1]
    return values.iloc[first].map(f).take(codes).set_axis(values.index)
