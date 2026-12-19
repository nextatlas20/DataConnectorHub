from impl.enrich import enrich_row


def test_enrich_row_hits_gazetteer():
    gazetteer = {("Main St 1", "Springfield", "US"): (39.78, -89.65)}
    out = enrich_row({"street": "Main St 1", "city": "Springfield", "country": "US"}, gazetteer)
    assert out["geo"].lat == 39.78


def test_enrich_row_miss_returns_none():
    out = enrich_row({"street": "Nowhere", "city": "X", "country": "US"}, {})
    assert out["geo"] is None
