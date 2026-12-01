# Incentive and Feedback Mechanisms

Catalogue of 36 incentive and feedback mechanisms for research data services, compiled in NFDI4Energy Task 1.2.1 (Deliverable D1.2.1.1, Task Area 1, Measure 1.2) from expert interviews, an analysis of existing platforms and the literature.

**Browse the catalogue:** https://nfdi4energy.github.io/incentive-and-feedback-mechanisms/

## Contents

| Path | Content |
|---|---|
| `data/mechanisms.json` | All mechanisms with classification, sources, evidence, feasibility, application and risks (**source of truth**) |
| `data/categories.json` | The eleven categories (eight incentive, three feedback) |
| `data/raw_items.json` | Raw items from interviews, platforms and literature and their assignment to mechanisms |
| `data/*.csv` | CSV exports, generated with `python scripts/export_csv.py` |
| `index.html` | GitHub Page (static, no build step) |

## Updating the data

1. Edit the JSON files in `data/`.
2. Run `python scripts/export_csv.py` to regenerate the CSV files.
3. Commit and push; GitHub Pages updates automatically.

Suggestions for new mechanisms or changed ratings are welcome as issues or pull requests.

## GitHub Pages

Settings → Pages → *Deploy from a branch* → `main` / `(root)`.

## Scales

- **Evidence of effectiveness:** Strong (experimental evidence with researchers or research data services) · Moderate (experimental evidence from other settings, ≥3 independent sources, or correlational studies) · Weak (single statements or conceptual proposals) · Unknown.
- **Effort:** Low · Medium · High (authors' estimate, to be validated with the service teams in D1.2.1.2).
- **Service-controllable:** Yes · Partly · No.

## Licence

CC BY 4.0. Please cite: NFDI4Energy (2026). *List of Incentive and Feedback Mechanisms* (D1.2.1.1).
