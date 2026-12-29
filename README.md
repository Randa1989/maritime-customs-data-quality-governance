# maritime-customs-data-quality-governance

\# Maritime \& Customs Data Quality Governance



Automated \*\*Governance-as-Code\*\* pipeline for auditing maritime and customs shipment records across core data quality dimensions (\*\*Completeness\*\*, \*\*Uniqueness\*\*, \*\*Validity\*\*, and \*\*Anomaly Detection\*\*), generating an automated governance scorecard.



\## Project Structure

\- `data/raw/customs\_shipments\_sample.csv` — Synthetic customs shipment sample dataset with injected anomalies for testing.

\- `src/make\_sample\_data.py` — Generates the sample dataset.

\- `src/dq\_checks.py` — Runs rule-based quality checks, IQR outlier detection on value-to-weight ratios, and computes the overall DQ score.

\- `src/generate\_report.py` — Generates `reports/dq\_scorecard.md`.

\- `reports/dq\_scorecard.md` — Latest automated governance scorecard.



\## Quick Start (CMD)

```cmd

pip install -r requirements.txt

python src\\make\_sample\_data.py

python src\\generate\_report.py

