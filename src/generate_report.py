from pathlib import Path
from dq_checks import run_dq_checks


def main():
    res = run_dq_checks()
    report = f"""# Maritime & Customs Data Quality Scorecard

- **Total Records Checked:** {res['total_rows']}
- **Overall DQ Score:** **{res['overall_dq_score_pct']}%**

## Quality Check Breakdown

| Check | Dimension | Failed Records |
| :--- | :--- | ---: |
| Missing `hs_code` | Completeness | {res['missing_hs_code']} |
| Missing `origin_country` | Completeness | {res['missing_origin_country']} |
| Duplicate `shipment_id` | Uniqueness | {res['duplicate_shipment_ids']} |
| Non-positive `weight_kg` | Validity | {res['invalid_weight_kg']} |
| Non-positive `declared_value_usd` | Validity | {res['invalid_declared_value_usd']} |
| Invalid `hs_code` length/format | Validity | {res['invalid_hs_code_format']} |
| Value-to-Weight Outliers (3x IQR) | Anomaly Detection | {res['value_to_weight_anomalies']} |

> *Note: Generated automatically via `src/generate_report.py` on sample dataset `data/raw/customs_shipments_sample.csv`.*
"""
    out_path = Path("reports/dq_scorecard.md")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(report, encoding="utf-8")
    print(f"Report saved to {out_path} (Score: {res['overall_dq_score_pct']}%)")


if __name__ == "__main__":
    main()