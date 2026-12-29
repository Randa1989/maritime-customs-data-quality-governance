# Maritime & Customs Data Quality Scorecard

- **Total Records Checked:** 500
- **Overall DQ Score:** **93.97%**

## Quality Check Breakdown

| Check | Dimension | Failed Records |
| :--- | :--- | ---: |
| Missing `hs_code` | Completeness | 56 |
| Missing `origin_country` | Completeness | 40 |
| Duplicate `shipment_id` | Uniqueness | 7 |
| Non-positive `weight_kg` | Validity | 15 |
| Non-positive `declared_value_usd` | Validity | 10 |
| Invalid `hs_code` length/format | Validity | 53 |
| Value-to-Weight Outliers (3x IQR) | Anomaly Detection | 37 |

> *Note: Generated automatically via `src/generate_report.py` on sample dataset `data/raw/customs_shipments_sample.csv`.*
