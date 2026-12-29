# Maritime & Customs Data Quality Governance

Automated **Governance-as-Code** pipeline for auditing supply chain and customs shipment records across **Completeness**, **Uniqueness**, **Validity**, and **Anomaly Detection**, generating an automated scorecard (`reports/dq_scorecard.md`).

## Dataset
- Audited against **DataCo Smart Supply Chain Dataset** (`DataCoSupplyChainDataset.csv` from Kaggle).
- Large raw CSV files are excluded via `.gitignore`.

## Project Structure
- `src/dq_checks.py` — Runs rule-based quality checks, 3x IQR outlier detection on value-to-quantity ratios, and computes the DQ score.
- `src/generate_report.py` — Generates `reports/dq_scorecard.md`.
- `reports/dq_scorecard.md` — Latest automated governance scorecard.
- `requirements.txt` — Python dependencies (`numpy`, `pandas`).

## Quick Start (CMD)
```cmd
pip install -r requirements.txt
python src\generate_report.py