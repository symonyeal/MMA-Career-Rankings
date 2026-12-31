"""PED / anti-doping annotations derived from auditable fight text.

The v1 source is intentionally conservative: only Greco rows whose official
details text explicitly says a fight was overturned for a failed drug test or
similar in-competition anti-doping violation are flagged. Broader athlete
sanctions that are not tied to a specific bout are not inferred here. The
rule itself is the model's (src/bouts.rs, `ped_text` and `ped_fighter`).
"""
from __future__ import annotations

import pandas as pd

from project_helpers import rule


def annotate_ped_flags(fights: pd.DataFrame) -> pd.DataFrame:
    """Add per-fight PED confirmation columns.

    Columns added:
    - ped_confirmed: details text confirms a fight-specific anti-doping issue.
    - ped_flagged_fighter: fighter named by the details text when inferable.
    - ped_confirmation_source: source field used for the flag.
    - ped_confirmation_detail: original details text for audit.
    """
    out = fights.copy()
    none = pd.Series(None, index=out.index, dtype="object")
    details = out.get("details_text", none).fillna("")
    name = lambda v: v if isinstance(v, str) else ""
    A = [rule("p", str(d), name(a), name(b))
         for d, a, b in zip(details, out.get("fighter_a", none), out.get("fighter_b", none))]
    out["ped_confirmed"] = pd.array([p for p, _ in A], dtype="boolean")
    out["ped_flagged_fighter"] = pd.Series([f or None for _, f in A], index=out.index, dtype="object")
    out["ped_confirmation_source"] = None
    out.loc[out["ped_confirmed"], "ped_confirmation_source"] = "Greco details_text"
    out["ped_confirmation_detail"] = None
    out.loc[out["ped_confirmed"], "ped_confirmation_detail"] = out.loc[out["ped_confirmed"], "details_text"]
    return out
