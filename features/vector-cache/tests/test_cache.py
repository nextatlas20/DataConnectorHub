from impl.cache import VectorCache


def test_cache_evicts_oldest():
    cache = VectorCache(capacity=2)
    cache.put("a", [1.0])
    cache.put("b", [2.0])
    cache.put("c", [3.0])
    assert cache.get("a") is None
    assert cache.get("c") == [3.0]
