# Incentive and Feedback Mechanisms

Catalogue of 33 incentive and feedback mechanisms for research data services, compiled in NFDI4Energy Task 1.2.1 (Deliverable D1.2.1.1, Task Area 1, Measure 1.2) from expert interviews, an analysis of existing platforms and the literature.

**Browse the catalogue:** https://nfdi4energy.github.io/incentive-and-feedback-mechanisms/

## Contents

| Path | Content |
|---|---|
| `data/mechanisms.json` | All mechanisms with description, classification, sources (with links), theoretical foundation and application in NFDI4Energy (**source of truth**) |
| `data/id_mapping_v1_to_v2.json` | Mapping of the mechanism IDs of version 1 (36 mechanisms) to version 2 (33 mechanisms) |
| `data/categories.json` | The eleven categories (eight incentive, three feedback) |
| `data/references.json` | Full citations and links of all cited works |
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

## Classification

Function (incentive, feedback, hybrid) · category · target behaviour (T1–T6) · target group · lifecycle phase. Evidence of effectiveness, effort and suitability for individual services are not rated in this catalogue; they are assessed with the service teams in D1.2.1.2.

## Origin of interview statements

`EI01`–`EI16` are the transcript numbers of the Measure 1.1 interview study (MAXQDA project; e.g. EI04 = Transkript_04, EI06&07 = joint interview Transkript_06_07; there is no EI13). The same IDs are used in D1.1.4.1 (Kerker et al., 2024) and Hoffart et al. (2026). Statements stem from the codes *Data Management > Incentives* and *NFDI4Energy Platform > Challenges* ("challenge analysis").

## Licence

CC BY 4.0. Please cite: NFDI4Energy (2026). *List of Incentive and Feedback Mechanisms* (D1.2.1.1).
