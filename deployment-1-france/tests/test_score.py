import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, score_machine, summarize

def test_load_rows():
    rows = load_rows()
    assert len(rows) == 120
    assert all("machine_failure" in r for r in rows)

def test_score_machine_keys():
    rows = load_rows()
    s = score_machine(rows[0])
    assert set(s.keys()) == {"udi", "points", "band", "reasons"}
    assert s["band"] in ("HIGH", "MEDIUM", "LOW")

def test_summarize():
    rows = load_rows()
    s = summarize(rows)
    assert s["rows"] == 120
    assert s["deployment"] == "france-mfg-predmaint"
    assert set(s["bands"].keys()) == {"HIGH", "MEDIUM", "LOW"}
    for b in s["bands"].values():
        assert "machines" in b and "observed_failures" in b

def test_all_bands_present_or_zero():
    rows = load_rows()
    s = summarize(rows)
    assert sum(b["machines"] for b in s["bands"].values()) == 120
