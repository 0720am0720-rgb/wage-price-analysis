
import pandas as pd

# 結合済みデータを読み込む
df = pd.read_csv("data/processed/wage_price_merged.csv")

# 名目賃金とCPIの上昇率の差を計算
df["wage_cpi_gap"] = (
    df["nominal_wage_yoy"] - df["cpi_all_yoy"]
)

# CPI前年比が存在するデータだけを抽出
valid = df.dropna(subset=["wage_cpi_gap"]).copy()

# 結果を保存
valid.to_csv(
    "data/processed/wage_cpi_gap.csv",
    index=False,
    encoding="utf-8-sig"
)

print("計算結果（最初の10件）:")
print(
    valid[
        ["year_month", "nominal_wage_yoy",
         "cpi_all_yoy", "wage_cpi_gap"]
    ].head(10).to_string(index=False)
)

print("\n最新10件:")
print(
    valid[
        ["year_month", "nominal_wage_yoy",
         "cpi_all_yoy", "wage_cpi_gap"]
    ].tail(10).to_string(index=False)
)

print("\n差の平均:")
print(valid["wage_cpi_gap"].mean())

print("\nプラス・マイナスの件数:")
print("プラス:", (valid["wage_cpi_gap"] > 0).sum())
print("マイナス:", (valid["wage_cpi_gap"] < 0).sum())
print("ゼロ:", (valid["wage_cpi_gap"] == 0).sum())
