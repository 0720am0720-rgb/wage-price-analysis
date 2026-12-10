
import pandas as pd

# 整形済みCPIデータを読み込む
df = pd.read_csv("data/processed/cpi_monthly_clean.csv")

# 前年同月比を計算
df["cpi_all_yoy"] = df["cpi_all"].pct_change(periods=12) * 100

df["cpi_ex_fresh_yoy"] = (
    df["cpi_ex_fresh"].pct_change(periods=12) * 100
)

# 結果を保存
df.to_csv(
    "data/processed/cpi_monthly_analysis.csv",
    index=False,
    encoding="utf-8-sig"
)

print("前年比を計算したデータ:")
print(df.tail(15).round(2))

print("\n前年比の欠損値:")
print(df[["cpi_all_yoy", "cpi_ex_fresh_yoy"]].isnull().sum())
