
import pandas as pd

file_path = "data/raw/cpi_monthly.csv"

# CSV読み込み
df = pd.read_csv(file_path, encoding="cp932")

# 必要な3列だけを抽出
df = df[["類・品目", "総合", "生鮮食品を除く総合"]].copy()

# 列名を整理
df.columns = ["year_month", "cpi_all", "cpi_ex_fresh"]

# 年月を文字列として統一
df["year_month"] = df["year_month"].astype(str)

# 2019年1月～2026年10月を抽出
df = df[
    (df["year_month"] >= "201901") &
    (df["year_month"] <= "202610")
].copy()

# 数値型に変換
df["cpi_all"] = pd.to_numeric(df["cpi_all"], errors="coerce")
df["cpi_ex_fresh"] = pd.to_numeric(
    df["cpi_ex_fresh"], errors="coerce"
)

# 分析用CSVとして保存
df.to_csv("data/processed/cpi_monthly_clean.csv", index=False, encoding="utf-8-sig")

print("抽出後の行数・列数:")
print(df.shape)

print("\n最初の5行:")
print(df.head())

print("\n最後の5行:")
print(df.tail())

print("\n欠損値:")
print(df.isnull().sum())
