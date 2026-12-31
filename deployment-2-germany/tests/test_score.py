import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, score_plate, summarize, FAULT_LABELS

def test_load_rows():
    rows = load_rows()
    assert len(rows) == 120
    assert all("any_fault" in r for r in rows)

def test_score_plate_keys():
    rows = load_rows()
    s = score_plate(rows[0])
    assert set(s.keys()) == {"points", "band", "reasons"}
    assert s["band"] in ("HIGH", "MEDIUM", "LOW")

def test_summarize():
    rows = load_rows()
    s = summarize(rows)
    assert s["rows"] == 120
    assert s["deployment"] == "germany-auto-quality-gate"
    assert set(s["bands"].keys()) == {"HIGH", "MEDIUM", "LOW"}
    assert set(s["fault_type_counts"].keys()) == set(FAULT_LABELS)
    assert sum(b["plates"] for b in s["bands"].values()) == 120

def test_build_summary_demo():
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
    from demo_server import build_summary
    s = build_summary()
    assert s["rows"] == 120
    assert len(s["sample_rows"]) == 3
