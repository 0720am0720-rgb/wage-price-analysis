
import pandas as pd

# 名目賃金の前年比データ
nominal_raw = pd.read_excel(
    "data/raw/wage_nominal.xls",
    sheet_name=0,
    header=None
)

nominal = nominal_raw.iloc[94:169, [0] + list(range(8, 20))].copy()

# 実質賃金の前年比データ
real_raw = pd.read_excel(
    "data/raw/wage_real.xls",
    sheet_name=0,
    header=None
)

real = real_raw.iloc[56:93, [0] + list(range(8, 20))].copy()

# 列名を設定
months = [
    "01", "02", "03", "04", "05", "06",
    "07", "08", "09", "10", "11", "12"
]

columns = ["year"] + months

nominal.columns = columns
real.columns = columns

# 年を数値に変換
nominal["year"] = pd.to_numeric(nominal["year"])
real["year"] = pd.to_numeric(real["year"])

# 月別データを縦長形式に変換
nominal = nominal.melt(
    id_vars="year",
    var_name="month",
    value_name="nominal_wage_yoy"
)

real = real.melt(
    id_vars="year",
    var_name="month",
    value_name="real_wage_yoy"
)

# 年月を結合
wage = pd.merge(
    nominal,
    real,
    on=["year", "month"]
)

# 数値に変換
wage["nominal_wage_yoy"] = pd.to_numeric(
    wage["nominal_wage_yoy"],
    errors="coerce"
)

wage["real_wage_yoy"] = pd.to_numeric(
    wage["real_wage_yoy"],
    errors="coerce"
)

# 年月を作成
wage["year_month"] = (
    wage["year"].astype(int).astype(str)
    + wage["month"]
)

# 2019年1月以降に絞る
wage = wage[
    (wage["year_month"] >= "201901")
    & (wage["year_month"] <= "202609")
].copy()

# 年月順に並べ替える
wage = wage.sort_values("year_month").reset_index(drop=True)

# 保存
wage.to_csv(
    "data/processed/wage_monthly_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

print("抽出した賃金データ:")
print(wage.head(10).to_string(index=False))

print("\n最新10件:")
print(wage.tail(10).to_string(index=False))

print("\n欠損値:")
print(wage.isnull().sum())

print("\nデータ件数:")
print(len(wage))
