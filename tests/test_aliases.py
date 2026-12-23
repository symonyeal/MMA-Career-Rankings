"""Fighter alias resolution via the staged tiger-millionaire export."""
from __future__ import annotations

from project_helpers import normalize_name_key


# Alias collapses known pair.
def test_alias():
    # "Francisco Figueredo" is the alias of "Francisco Figueiredo" in
    # the staged tiger-millionaire fighter_aliases.csv.
    alias_key = normalize_name_key("Francisco Figueredo")
    canonical_key = normalize_name_key("Francisco Figueiredo")
    assert alias_key == canonical_key


# Alias disabled when requested.
def test_disabled_alias():
    alias_key = normalize_name_key("Francisco Figueredo", apply_aliases=False)
    canonical_key = normalize_name_key("Francisco Figueiredo", apply_aliases=False)
    assert alias_key != canonical_key


# Unknown name passes through.
def test_unknown_name():
    assert normalize_name_key("Israel Adesanya") == "israel adesanya"
    assert normalize_name_key("  Israel Adesanya  ") == "israel adesanya"


# A sherdog disambiguation suffix is not part of a bout identity.
def test_sherdog_suffix():
    assert normalize_name_key("Bruno Silva (sherdog:118601)") == "bruno silva"
    assert normalize_name_key(
        "Bruno Silva (sherdog:118601)", compact=True
    ) == "brunosilva"


# A project owned global alias joins canonical name drift.
def test_global_alias():
    assert normalize_name_key("Patricio Pitbull") == normalize_name_key("Patricio Freire")
