"""Germany automotive supplier quality-gate scorecard (simulated client deployment).

Real data: UCI Steel Plates Faults, 1,941 instances, 27 features, 7 fault types.
data/steel_sample.csv holds the first 120 real rows converted to CSV.
The plant, the supplier quality process, and every revenue figure are a simulation.
No real client is named.
"""
import csv
import os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "steel_sample.csv")
FAULT_LABELS = ["Pastry", "Z_Scratch", "K_Scatch", "Stains", "Dirtiness", "Bumps", "Other_Faults"]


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


def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            faults = {lab: _i(r[lab]) for lab in FAULT_LABELS}
            any_fault = any(v == 1 for v in faults.values())
            fault_name = next((lab for lab in FAULT_LABELS if faults[lab] == 1), "none")
            rows.append({
                "x_min": _f(r["X_Minimum"]),
                "x_max": _f(r["X_Maximum"]),
                "pixels_areas": _f(r["Pixels_Areas"]),
                "sum_lum": _f(r["Sum_of_Luminosity"]),
                "min_lum": _f(r["Minimum_of_Luminosity"]),
                "max_lum": _f(r["Maximum_of_Luminosity"]),
                "thickness": _f(r["Steel_Plate_Thickness"]),
                "edges_index": _f(r["Edges_Index"]),
                "empty_index": _f(r["Empty_Index"]),
                "square_index": _f(r["Square_Index"]),
                "outside_x_index": _f(r["Outside_X_Index"]),
                "outside_global_index": _f(r["Outside_Global_Index"]),
                "log_areas": _f(r["LogOfAreas"]),
                "luminosity_index": _f(r["Luminosity_Index"]),
                "type_a300": _i(r["TypeOfSteel_A300"]),
                "type_a400": _i(r["TypeOfSteel_A400"]),
                "faults": faults,
                "any_fault": any_fault,
                "fault_type": fault_name,
            })
    return rows


def score_plate(row):
    points = 0
    reasons = []
    if row["edges_index"] > 0.5:
        points += 2
        reasons.append("edges index > 0.5")
    if row["empty_index"] < 0.3:
        points += 1
        reasons.append("empty index < 0.3")
    if row["thickness"] < 50:
        points += 1
        reasons.append("thin plate (<50)")
    if row["luminosity_index"] > 0.8 or row["luminosity_index"] < 0.2:
        points += 1
        reasons.append("extreme luminosity index")
    if row["outside_global_index"] > 0.5:
        points += 1
        reasons.append("outside global index > 0.5")
    if row["type_a400"] == 1:
        points += 1
        reasons.append("steel type A400")
    if points >= 5:
        band = "HIGH"
    elif points >= 3:
        band = "MEDIUM"
    else:
        band = "LOW"
    return {"points": points, "band": band, "reasons": reasons}


def summarize(rows):
    scored = [(row, score_plate(row)) for row in rows]
    total = len(scored)
    faults = sum(1 for row, _ in scored if row["any_fault"])
    fault_counts = {}
    for lab in FAULT_LABELS:
        fault_counts[lab] = sum(1 for row, _ in scored if row["faults"][lab] == 1)
    bands = {}
    for name in ("HIGH", "MEDIUM", "LOW"):
        subset = [(row, s) for row, s in scored if s["band"] == name]
        obs = sum(1 for row, _ in subset if row["any_fault"])
        bands[name] = {
            "plates": len(subset),
            "observed_faults": obs,
            "observed_fault_rate": round(obs / len(subset), 4) if subset else None,
        }
    return {
        "deployment": "germany-auto-quality-gate",
        "dataset": "UCI Steel Plates Faults (Buscema et al. 2010)",
        "rows": total,
        "observed_faults": faults,
        "observed_fault_rate": round(faults / total, 4) if total else 0.0,
        "fault_type_counts": fault_counts,
        "bands": bands,
    }


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    print(summarize(rows))
