# Manual table extraction provenance

Both CSV files are transcriptions of **S8**, the author-hosted MobileDev-Bench preprint at commit `44aefc849f03d3a146d0c2e8979d3d22bc608e12`. The PDF path, immutable URL, and SHA-256 are in `sources/register.json`.

- `mobiledev-table2.csv`: all 19 per-repository instance counts, PDF page 5, Table 2.
- `mobiledev-table9.csv`: overall rows for four models in two retrieval conditions, PDF page 21, Table 9.

Extraction date: December 5, 2026. Text was extracted using `pdftotext -layout`; both pages were also rendered and visually inspected to confirm columns and values. This is a single-reviewer extraction, not double independent data entry. Framework counts were checked against Table 7. The original PDF is not redistributed here.

Table 9's reported percentages and nominal task counts are retained separately. The audit's standardized all-407 percentages are derived arithmetic, not new measured model results. See `docs/07-mobiledev-appraisal.md` for denominator and protocol limitations.

## METR paper claims — December 9

`metr-paper-v2.json` contains selected claims manually extracted from S15's versioned PDF text, with printed page and section locators. The paper checksum is recorded; the PDF is cached locally and not redistributed. These claims are compared to S1's released CSV by `analysis/metr_paper_audit.py`. This is a single-reviewer extraction, not independent double entry. Paper counts are preserved even when they disagree with the CSV.

## Copilot aggregate claims — December 9, pass 2

`copilot-paper-v1.json` records selected claims from S16, including page locators, the versioned PDF checksum, timing definitions, recruitment counts and limitations. Figures 1 and 4 were rendered and visually inspected. This is single-reviewer extraction. `analysis/copilot_summary_audit.py` checks arithmetic from published rounded aggregates; it does not reconstruct participant observations or infer task-only failures from joint task/survey completion counts.
