"""France manufacturing predictive-maintenance risk scorecard (simulated client deployment).

Real data: UCI AI4I 2020 Predictive Maintenance Dataset, CC BY 4.0, 10,000 rows.
data/ai4i_sample.csv holds the first 120 real rows.
The plant, the country rollout, and every revenue figure are a simulation.
No real client or patient is named.
"""
import csv
import os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "ai4i_sample.csv")


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            air = _f(r["Air temperature [K]"])
            proc = _f(r["Process temperature [K]"])
            rpm = _f(r["Rotational speed [rpm]"])
            torque = _f(r["Torque [Nm]"])
            wear = _f(r["Tool wear [min]"])
            rows.append({
                "udi": r["UDI"],
                "product_id": r["Product ID"],
                "type": r["Type"],
                "air_temp_k": air,
                "process_temp_k": proc,
                "temp_delta_k": round(proc - air, 2),
                "rotational_speed_rpm": rpm,
                "torque_nm": torque,
                "tool_wear_min": wear,
                "machine_failure": r["Machine failure"].strip() == "1",
                "twf": r["TWF"].strip() == "1",
                "hdf": r["HDF"].strip() == "1",
                "pwf": r["PWF"].strip() == "1",
                "osf": r["OSF"].strip() == "1",
                "rnf": r["RNF"].strip() == "1",
            })
    return rows


def score_machine(row):
    """Transparent rule scorecard. Points are planning assumptions, not a fitted model."""
    points = 0
    reasons = []
    if row["tool_wear_min"] >= 200:
        points += 2
        reasons.append("tool wear >= 200 min")
    elif row["tool_wear_min"] >= 120:
        points += 1
        reasons.append("tool wear 120-199 min")
    if row["torque_nm"] >= 55:
        points += 2
        reasons.append("torque >= 55 Nm")
    elif row["torque_nm"] >= 45:
        points += 1
        reasons.append("torque 45-54 Nm")
    if row["temp_delta_k"] <= 8.5:
        points += 1
        reasons.append("small temp delta (heat dissipation risk)")
    if row["rotational_speed_rpm"] < 1300:
        points += 1
        reasons.append("low rotational speed")
    if row["type"] == "L":
        points += 1
        reasons.append("low quality variant (L)")
    if points >= 5:
        band = "HIGH"
    elif points >= 3:
        band = "MEDIUM"
    else:
        band = "LOW"
    return {"udi": row["udi"], "points": points, "band": band, "reasons": reasons}


def summarize(rows):
    scored = [(row, score_machine(row)) for row in rows]
    total = len(scored)
    failures = sum(1 for row, _ in scored if row["machine_failure"])
    bands = {}
    for name in ("HIGH", "MEDIUM", "LOW"):
        subset = [(row, s) for row, s in scored if s["band"] == name]
        obs = sum(1 for row, _ in subset if row["machine_failure"])
        bands[name] = {
            "machines": len(subset),
            "observed_failures": obs,
            "observed_failure_rate": round(obs / len(subset), 4) if subset else None,
        }
    return {
        "deployment": "france-mfg-predmaint",
        "dataset": "UCI AI4I 2020 Predictive Maintenance (Matzka 2020)",
        "rows": total,
        "observed_failures": failures,
        "observed_failure_rate": round(failures / total, 4) if total else 0.0,
        "mean_tool_wear_min": round(sum(r["tool_wear_min"] for r in rows) / total, 2) if total else 0.0,
        "mean_torque_nm": round(sum(r["torque_nm"] for r in rows) / total, 2) if total else 0.0,
        "bands": bands,
    }


if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    print(summarize(rows))
