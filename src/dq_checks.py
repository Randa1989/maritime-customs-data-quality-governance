import pandas as pd
import numpy as np


def run_dq_checks(csv_path: str = "data/raw/customs_shipments_sample.csv") -> dict:
    df = pd.read_csv(csv_path, dtype={"hs_code": str})
    total_rows = len(df)

    # 1. الاكتمال (Completeness)
    missing_hs = int(df["hs_code"].isna().sum() + (df["hs_code"].fillna("").str.strip() == "").sum())
    missing_origin = int(df["origin_country"].isna().sum())

    # 2. التفرد (Uniqueness)
    duplicate_shipments = int(df["shipment_id"].duplicated().sum())

    # 3. الصحة والاتساق (Validity)
    invalid_weight = int((df["weight_kg"] <= 0).sum())
    invalid_value = int((df["declared_value_usd"] <= 0).sum())
    invalid_hs_format = int(
        df["hs_code"].fillna("").str.strip().apply(lambda x: x != "" and (not x.isdigit() or len(x) not in (6, 8))).sum()
    )

    # 4. كشف الشذوذ (Anomaly Detection) على نسبة القيمة / الوزن باستخدام IQR
    valid_mask = (df["weight_kg"] > 0) & (df["declared_value_usd"] > 0)
    ratio = df.loc[valid_mask, "declared_value_usd"] / df.loc[valid_mask, "weight_kg"]
    q1, q3 = ratio.quantile(0.25), ratio.quantile(0.75)
    iqr = q3 - q1
    upper_bound = q3 + 3.0 * iqr
    anomalies_count = int((ratio > upper_bound).sum())

    # 5. حساب بطاقة الأداء (Data Quality Score %)
    total_checks = total_rows * 6
    total_issues = missing_hs + missing_origin + duplicate_shipments + invalid_weight + invalid_value + invalid_hs_format
    dq_score = round((1 - total_issues / total_checks) * 100, 2)

    return {
        "total_rows": total_rows,
        "missing_hs_code": missing_hs,
        "missing_origin_country": missing_origin,
        "duplicate_shipment_ids": duplicate_shipments,
        "invalid_weight_kg": invalid_weight,
        "invalid_declared_value_usd": invalid_value,
        "invalid_hs_code_format": invalid_hs_format,
        "value_to_weight_anomalies": anomalies_count,
        "overall_dq_score_pct": dq_score,
    }


if __name__ == "__main__":
    results = run_dq_checks()
    for k, v in results.items():
        print(f"{k}: {v}")