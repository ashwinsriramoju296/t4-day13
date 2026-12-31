"""Italy luxury-retail demand-forecast scorecard (simulated client deployment).

Real data: UCI Online Retail (Chen 2015), CC BY 4.0, 541,909 line items.
data/online_retail_italy_sample.csv holds 120 real line items with Country = Italy.
The brand, the demand-forecast product, and every revenue figure are a simulation.
No real client is named.
"""
import csv
import os
from collections import defaultdict
from datetime import datetime

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "online_retail_italy_sample.csv")


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def _i(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return 0


def _parse_date(v):
    for fmt in ("%m/%d/%Y %H:%M", "%d/%m/%Y %H:%M", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(v.strip(), fmt)
        except ValueError:
            continue
    return None


def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            qty = _i(r["Quantity"])
            price = _f(r["UnitPrice"])
            dt = _parse_date(r["InvoiceDate"])
            rows.append({
                "invoice_no": r["InvoiceNo"],
                "stock_code": r["StockCode"],
                "description": r["Description"],
                "quantity": qty,
                "invoice_date": r["InvoiceDate"],
                "date": dt.date().isoformat() if dt else None,
                "unit_price": price,
                "line_value": round(qty * price, 2),
                "customer_id": r["CustomerID"],
                "country": r["Country"],
            })
    return rows


def forecast_product(rows, top_n=5):
    """Transparent 7-day moving-average forecast per top product by quantity."""
    by_product = defaultdict(lambda: defaultdict(int))
    for r in rows:
        if r["date"] is None:
            continue
        by_product[r["stock_code"]][r["date"]] += r["quantity"]
    totals = {p: sum(d.values()) for p, d in by_product.items()}
    top = sorted(totals, key=lambda p: totals[p], reverse=True)[:top_n]
    out = []
    for p in top:
        daily = sorted(by_product[p].items())
        last7 = [q for _, q in daily[-7:]]
        avg = sum(last7) / len(last7) if last7 else 0.0
        out.append({
            "stock_code": p,
            "total_quantity": totals[p],
            "days_observed": len(daily),
            "avg_daily_qty_last7": round(avg, 2),
            "forecast_next_7_days": round(avg * 7, 2),
        })
    return out


def summarize(rows):
    total = len(rows)
    total_qty = sum(r["quantity"] for r in rows)
    total_value = round(sum(r["line_value"] for r in rows), 2)
    products = set(r["stock_code"] for r in rows)
    customers = set(r["customer_id"] for r in rows if r["customer_id"])
    by_day = defaultdict(int)
    for r in rows:
        if r["date"]:
            by_day[r["date"]] += r["quantity"]
    return {
        "deployment": "italy-luxury-demand-forecast",
        "dataset": "UCI Online Retail (Chen 2015), Italy rows",
        "rows": total,
        "unique_products": len(products),
        "unique_customers": len(customers),
        "total_quantity": total_qty,
        "total_line_value": total_value,
        "date_range": (min(by_day) if by_day else None, max(by_day) if by_day else None),
        "top_products": forecast_product(rows, 5),
    }


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    print(summarize(rows))
