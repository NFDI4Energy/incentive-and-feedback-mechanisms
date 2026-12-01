"""Generate CSV exports from the JSON source files in data/.

Usage: python scripts/export_csv.py
The JSON files are the single source of truth; the CSV files are derived.
"""
import csv, json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"

def join(v):
    return "; ".join(v) if isinstance(v, list) else v

mechs = json.loads((DATA / "mechanisms.json").read_text(encoding="utf-8"))
cols = ["id", "title", "function", "category", "incentive_logic", "reward_type", "feedback_form",
        "target_behaviours", "target_groups", "lifecycle_phases", "channel", "description",
        "theoretical_foundation", "sources_interviews", "sources_platforms", "sources_literature",
        "evidence_level", "evidence_rationale", "effort", "service_controllable", "feasibility_notes",
        "application_nfdi4energy", "risks"]
with open(DATA / "mechanisms.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for m in mechs:
        w.writerow([m["id"], m["title"], m["function"], m["category"], m["incentive_logic"], m["reward_type"],
                    m["feedback_form"], join(m["target_behaviours"]), join(m["target_groups"]),
                    join(m["lifecycle_phases"]), m["channel"], m["description"], m["theoretical_foundation"],
                    m["sources"]["interviews"], m["sources"]["platforms"], m["sources"]["literature"],
                    m["evidence"]["level"], m["evidence"]["rationale"], m["feasibility"]["effort"],
                    m["feasibility"]["service_controllable"], m["feasibility"]["notes"],
                    m["application_nfdi4energy"], m["risks"]])

raw = json.loads((DATA / "raw_items.json").read_text(encoding="utf-8"))
with open(DATA / "raw_items.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["source_type", "source", "raw_item", "mechanisms"])
    for r in raw:
        w.writerow([r["source_type"], r["source"], r["raw_item"], join(r["mechanisms"])])
print(f"Wrote {len(mechs)} mechanisms and {len(raw)} raw items.")
