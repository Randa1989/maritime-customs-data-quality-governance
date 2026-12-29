from pathlib import Path
from dq_checks import run_dq_checks


def main():
    res = run_dq_checks()
    report = f"""# Maritime & Customs Data Quality Scorecard

- **Dataset:** `{res['dataset']}`
- **Total Records Checked:** {res['total_rows']}
- **Overall DQ Score:** **{res['overall_dq_score_pct']}%**

## Quality Check Breakdown

| Check | Dimension | Failed Records |
| :--- | :--- | ---: |
| Missing `Order Country` | Completeness | {res['missing_order_country']} |
| Missing `Order Status` | Completeness | {res['missing_order_status']} |
| Duplicate `Order Item Id` | Uniqueness | {res['duplicate_order_item_ids']} |
| Non-positive `Order Item Quantity` | Validity | {res['non_positive_quantity']} |
| Non-positive `Order Item Total` | Validity | {res['non_positive_order_item_total']} |
| Non-positive `Product Price` | Validity | {res['non_positive_product_price']} |
| Value-to-Quantity Outliers (3x IQR) | Anomaly Detection | {res['value_to_qty_outliers_3x_iqr']} |

> *Note: Generated automatically via `src/generate_report.py` on DataCo Smart Supply Chain dataset.*
"""
    out_path = Path("reports/dq_scorecard.md")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(report, encoding="utf-8")
    print(f"Report saved to {out_path} (Score: {res['overall_dq_score_pct']}%)")


if __name__ == "__main__":
    main()