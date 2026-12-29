# Maritime & Customs Data Quality Scorecard

- **Dataset:** `DataCoSupplyChainDataset.csv`
- **Total Records Checked:** 180519
- **Overall DQ Score:** **100.0%**

## Quality Check Breakdown

| Check | Dimension | Failed Records |
| :--- | :--- | ---: |
| Missing `Order Country` | Completeness | 0 |
| Missing `Order Status` | Completeness | 0 |
| Duplicate `Order Item Id` | Uniqueness | 0 |
| Non-positive `Order Item Quantity` | Validity | 0 |
| Non-positive `Order Item Total` | Validity | 0 |
| Non-positive `Product Price` | Validity | 0 |
| Value-to-Quantity Outliers (3x IQR) | Anomaly Detection | 471 |

> *Note: Generated automatically via `src/generate_report.py` on DataCo Smart Supply Chain dataset.*
