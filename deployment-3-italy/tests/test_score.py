import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, summarize, forecast_product

def test_load_rows():
    rows = load_rows()
    assert len(rows) == 120
    assert all(r["country"] == "Italy" for r in rows)

def test_summarize():
    rows = load_rows()
    s = summarize(rows)
    assert s["rows"] == 120
    assert s["deployment"] == "italy-luxury-demand-forecast"
    assert s["unique_products"] > 0
    assert len(s["top_products"]) <= 5
    assert sum(p["total_quantity"] for p in s["top_products"]) > 0

def test_forecast_product():
    rows = load_rows()
    fc = forecast_product(rows, 3)
    assert len(fc) <= 3
    for p in fc:
        assert "forecast_next_7_days" in p
