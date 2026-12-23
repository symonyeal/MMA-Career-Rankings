"""The shared page store: what a reader stores is what a reader gets back."""
from __future__ import annotations


import pytest

from loaders.page_cache import STORE_NAME, PageCache, open_cache


PAGE = "<html><body>Ünïcode • 東京 <p>fight card</p></body></html>"


# A stored page reads back byte for byte.
def test_byte_exact(tmp_path):
    cache = open_cache(tmp_path)
    cache.put("events", "4088", PAGE)
    assert cache.get("events", "4088") == PAGE


# A page never stored is none rather than an error.
def test_missing_page_none(tmp_path):
    assert open_cache(tmp_path).get("events", "never-fetched") is None


# Kinds do not collide on a shared key.
def test_kinds(tmp_path):
    cache = open_cache(tmp_path)
    cache.put("events", "17", "event page")
    cache.put("fighters", "17", "fighter page")
    assert cache.get("events", "17") == "event page"
    assert cache.get("fighters", "17") == "fighter page"


# Refetching a page replaces it rather than duplicating it.
def test_page_replacement(tmp_path):
    cache = open_cache(tmp_path)
    cache.put("events", "1", "first")
    cache.put("events", "1", "second")
    assert cache.get("events", "1") == "second"
    assert cache.counts() == {"events": 1}


# A numeric key and its text form are one page.
def test_numeric_page_key(tmp_path):
    """Callers pass ids from parsed HTML and from parquet, so both shapes arrive."""
    cache = open_cache(tmp_path)
    cache.put("fighters", 4088, "page")
    assert cache.get("fighters", "4088") == "page"


# The store lives inside the cache directory.
def test_store_inside_cache(tmp_path):
    open_cache(tmp_path).put("events", "1", "x")
    assert (tmp_path / STORE_NAME).is_file()
    # One file for the whole cache is the point; WAL sidecars are transient.
    assert sorted(p.name for p in tmp_path.iterdir() if not p.name.startswith(STORE_NAME)) == []


# An already open store is passed through not reopened.
def test_already_open(tmp_path):
    cache = open_cache(tmp_path)
    assert open_cache(cache) is cache


# Items and keys read every page of one kind in order.
def test_items_keys_order(tmp_path):
    cache = open_cache(tmp_path)
    for key in ("30", "10", "20"):
        cache.put("events", key, f"page {key}")
    assert cache.keys("events") == ["10", "20", "30"]
    assert [text for _, text in cache.items("events")] == ["page 10", "page 20", "page 30"]
    assert cache.keys("fighters") == []


# A store survives being closed and reopened.
def test_reopen_store(tmp_path):
    with PageCache(tmp_path / STORE_NAME) as cache:
        cache.put("events", "1", PAGE)
    with PageCache(tmp_path / STORE_NAME) as reopened:
        assert reopened.get("events", "1") == PAGE


# Empty and large pages round trip.
@pytest.mark.parametrize("length", [0, 500_000], ids=["empty", "large"])
def test_page_roundtrip(tmp_path, length):
    text = "x" * length
    cache = open_cache(tmp_path)
    cache.put("fighters", "1", text)
    assert cache.get("fighters", "1") == text
