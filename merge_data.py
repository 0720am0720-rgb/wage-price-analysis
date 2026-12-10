
import pandas as pd

# 賃金データを読み込む
wage = pd.read_csv("data/processed/wage_monthly_clean.csv")

# CPIデータを読み込む
cpi = pd.read_csv("data/processed/cpi_monthly_analysis.csv")

# 年月をキーに結合
df = pd.merge(
    wage,
    cpi,
    on="year_month",
    how="inner"
)

# 年月順に並べ替える
df = df.sort_values("year_month").reset_index(drop=True)

# 結果を保存
df.to_csv(
    "data/processed/wage_price_merged.csv",
    index=False,
    encoding="utf-8-sig"
)

print("結合後のデータ:")
print(df.head(10).to_string(index=False))

print("\n最新10件:")
print(df.tail(10).to_string(index=False))

print("\nデータの行数・列数:")
print(df.shape)

print("\n欠損値:")
print(df.isnull().sum())
