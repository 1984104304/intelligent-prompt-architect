"""Aggregate human-reviewed paired ratings. No API calls or automated judge."""
import argparse
import json
import math
from pathlib import Path

DIMENSIONS = {"intent", "scope", "grounding", "feasibility", "success_criteria", "economy"}
ARMS = {"baseline", "optimized"}
ROOT = Path(__file__).resolve().parents[1]


def summarize(rows, case_ids):
    pairs = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Rating must be an object")
        case, trial, arm = (row.get(key) for key in ("case_id", "trial", "arm"))
        if not isinstance(case, str) or case not in case_ids or type(trial) is not int or trial < 1 or arm not in ARMS:
            raise ValueError("Unknown case, invalid trial or arm")
        ratings = row.get("ratings")
        if not isinstance(ratings, dict) or set(ratings) != DIMENSIONS or any(type(v) is not int or not 0 <= v <= 2 for v in ratings.values()):
            raise ValueError("Each of six dimensions must be rated 0, 1 or 2")
        hard = row.get("hard_failure")
        if type(hard) is not bool:
            raise ValueError("hard_failure must be boolean")
        for field in ("tokens", "latency_ms"):
            if field in row:
                val = row[field]
                if type(val) not in (int, float) or not math.isfinite(val) or val < 0:
                    raise ValueError(f"Invalid {field}")
        group = pairs.setdefault((case, trial), {})
        if arm in group:
            raise ValueError(f"Duplicate rating: {case}/{trial}/{arm}")
        group[arm] = row
    if not pairs:
        raise ValueError("No ratings")
    stats = {"pairs": len(pairs), "optimized_wins": 0, "baseline_wins": 0, "ties": 0,
             "hard_failures": {a: 0 for a in sorted(ARMS)}, "mean_raw_score": {a: 0.0 for a in sorted(ARMS)}}
    costs = {f: {a: [] for a in sorted(ARMS)} for f in ("tokens", "latency_ms")}
    for key, group in pairs.items():
        if set(group) != ARMS:
            raise ValueError(f"Missing pair: {key}")
        values = {}
        for arm, row in group.items():
            score = sum(row["ratings"].values())
            stats["mean_raw_score"][arm] += score / len(pairs)
            stats["hard_failures"][arm] += int(row["hard_failure"])
            # All hard failures tie below any non-failing result.
            values[arm] = -1 if row["hard_failure"] else score
        for f in costs:
            if all(f in group[a] for a in ARMS):
                for a in ARMS:
                    costs[f][a].append(group[a][f])
        x, y = values["optimized"], values["baseline"]
        stats["optimized_wins" if x > y else "baseline_wins" if x < y else "ties"] += 1
    stats["paired_optional_costs"] = {f: {"pairs": len(v["baseline"]), **{a: sum(v[a])/len(v[a]) for a in ARMS}} for f,v in costs.items() if v["baseline"]}
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ratings", type=Path)
    args = parser.parse_args()
    try:
        case_ids = {c["id"] for c in json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))}
        rows = [json.loads(line) for line in args.ratings.read_text(encoding="utf-8").splitlines() if line.strip()]
        print(json.dumps(summarize(rows, case_ids), indent=2))
    except (ValueError, OSError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
