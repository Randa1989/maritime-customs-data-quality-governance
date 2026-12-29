from pathlib import Path
import pandas as pd


def _pick_col(df: pd.DataFrame, candidates: list[str]) -> str | None:
    for c in candidates:
        if c in df.columns:
            return c
    return None


def run_dq_checks(csv_path: str = "data/raw/DataCoSupplyChainDataset.csv") -> dict:
    path = Path(csv_path)
    df = pd.read_csv(path, encoding="latin1", low_memory=False)
    total_rows = len(df)

    col_item_id = _pick_col(df, ["Order Item Id", "Order Id"])
    col_country = _pick_col(df, ["Order Country", "Customer Country"])
    col_qty = _pick_col(df, ["Order Item Quantity"])
    col_total = _pick_col(df, ["Order Item Total", "Sales"])
    col_price = _pick_col(df, ["Order Item Product Price", "Product Price"])
    col_status = _pick_col(df, ["Order Status"])

    # 1. الاكتمال (Completeness)
    missing_country = int(df[col_country].isna().sum()) if col_country else 0
    missing_status = int(df[col_status].isna().sum()) if col_status else 0

    # 2. التفرد (Uniqueness)
    duplicate_items = int(df[col_item_id].duplicated().sum()) if col_item_id else 0

    # 3. الصحة (Validity)
    invalid_qty = int((pd.to_numeric(df[col_qty], errors="coerce") <= 0).sum()) if col_qty else 0
    invalid_total = int((pd.to_numeric(df[col_total], errors="coerce") <= 0).sum()) if col_total else 0
    invalid_price = int((pd.to_numeric(df[col_price], errors="coerce") <= 0).sum()) if col_price else 0

    # 4. كشف الشذوذ (Anomaly Detection) على نسبة القيمة / الكمية باستخدام 3x IQR
    anomalies_count = 0
    if col_qty and col_total:
        qty = pd.to_numeric(df[col_qty], errors="coerce")
        tot = pd.to_numeric(df[col_total], errors="coerce")
        mask = (qty > 0) & (tot > 0)
        ratio = (tot[mask] / qty[mask]).dropna()
        if len(ratio) > 0:
            q1, q3 = ratio.quantile(0.25), ratio.quantile(0.75)
            iqr = q3 - q1
            upper_bound = q3 + 3.0 * iqr
            anomalies_count = int((ratio > upper_bound).sum())

    # 5. حساب بطاقة الأداء (Overall DQ Score %)
    checks_counts = [
        missing_country,
        missing_status,
        duplicate_items,
        invalid_qty,
        invalid_total,
        invalid_price,
    ]
    total_checks = max(total_rows * len(checks_counts), 1)
    total_issues = sum(checks_counts)
    dq_score = round((1 - total_issues / total_checks) * 100, 2)

    return {
        "dataset": path.name,
        "total_rows": total_rows,
        "missing_order_country": missing_country,
        "missing_order_status": missing_status,
        "duplicate_order_item_ids": duplicate_items,
        "non_positive_quantity": invalid_qty,
        "non_positive_order_item_total": invalid_total,
        "non_positive_product_price": invalid_price,
        "value_to_qty_outliers_3x_iqr": anomalies_count,
        "overall_dq_score_pct": dq_score,
    }


if __name__ == "__main__":
    results = run_dq_checks()
    for k, v in results.items():
        print(f"{k}: {v}")