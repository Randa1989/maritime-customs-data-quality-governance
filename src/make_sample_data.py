from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 500

df = pd.DataFrame({
    "shipment_id": [f"SHP-{10000 + i}" for i in range(n)],
    "container_no": [f"MSKU{rng.integers(1000000, 9999999)}" for _ in range(n)],
    "hs_code": rng.choice(["847130", "851762", "271019", "300490", "99999", ""], size=n, p=[0.22, 0.22, 0.2, 0.2, 0.1, 0.06]),
    "origin_country": rng.choice(["CN", "IN", "AE", "DE", "US", None], size=n, p=[0.28, 0.18, 0.15, 0.15, 0.16, 0.08]),
    "carrier": rng.choice(["Carrier_A", "Carrier_B", "Carrier_C", "Carrier_D"], size=n),
    "weight_kg": np.round(rng.lognormal(mean=8.5, sigma=1.1, size=n), 2),
    "declared_value_usd": np.round(rng.lognormal(mean=10.5, sigma=1.2, size=n), 2),
})

# حقن عيوب جودة بيانات عمداً لاختبار الحوكمة
df.loc[rng.choice(n, 15, replace=False), "weight_kg"] = -50.0
df.loc[rng.choice(n, 10, replace=False), "declared_value_usd"] = 0.0
df.loc[rng.choice(n, 8, replace=False), "shipment_id"] = df["shipment_id"].iloc[0]
df.loc[rng.choice(n, 6, replace=False), "declared_value_usd"] *= 40  # شذوذ قيمة/وزن

out_path = Path("data/raw/customs_shipments_sample.csv")
out_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(out_path, index=False)
print(f"Saved {len(df)} rows to {out_path}")