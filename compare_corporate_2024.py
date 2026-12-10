from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent / "data" / "raw"
configs = [
    ("1億円以上", "corporate_1oku_over.csv", 5),
    ("1億円未満", "corporate_under_1oku.csv", 8),
]

metric_cols = [
    "売上高(当期末)【百万円】",
    "経常利益(当期末)【百万円】",
    "従業員給与(当期末)【百万円】",
    "期中平均従業員数(当期末)【人】",
    "売上高経常利益率(当期末)【％】",
    "付加価値(当期末)【百万円】",
    "付加価値率(当期末)【％】",
    "従業員一人当付加価値(当期末)【万円】",
]

series_by_scale = {}

for label, filename, header_row in configs:
    filepath = base_dir / filename
    df = pd.read_csv(filepath, encoding="cp932", header=header_row)
    row_2024 = df[df["年  期"].astype(str).str.strip() == "2024年度"]
    if len(row_2024) != 1:
        raise ValueError(f"{filename} の2024年度行数が想定外です: {len(row_2024)}")

    record = row_2024.iloc[0]
    cleaned = {}
    for col in metric_cols:
        val_str = str(record[col]).replace(",", "").strip()
        cleaned[col] = pd.to_numeric(val_str, errors="coerce")

    # 算出指標（1人当たりは【万円】単位）
    cleaned["従業員1人当たり給与（算出）【万円】"] = (
        cleaned["従業員給与(当期末)【百万円】"] * 100 / cleaned["期中平均従業員数(当期末)【人】"]
    )
    cleaned["従業員1人当たり付加価値（算出検算）【万円】"] = (
        cleaned["付加価値(当期末)【百万円】"] * 100 / cleaned["期中平均従業員数(当期末)【人】"]
    )
    cleaned["付加価値に占める従業員給与比率（算出）【％】"] = (
        cleaned["従業員給与(当期末)【百万円】"] / cleaned["付加価値(当期末)【百万円】"] * 100
    )

    series_by_scale[label] = pd.Series(cleaned)

calc_df = pd.DataFrame(series_by_scale)
calc_df["差（1億円以上 - 1億円未満）"] = calc_df["1億円以上"] - calc_df["1億円未満"]
calc_df["倍率（1億円以上 / 1億円未満）"] = calc_df["1億円以上"] / calc_df["1億円未満"]

calc_df.index.name = "指標・算出項目"

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 140)

print("=== 2024年度 資本金規模別 算出指標・差・倍率 ===")
for idx, row in calc_df.iterrows():
    v_over = row["1億円以上"]
    v_under = row["1億円未満"]
    diff = row["差（1億円以上 - 1億円未満）"]
    ratio = row["倍率（1億円以上 / 1億円未満）"]
    print(f"{idx}")
    print(f"  1億円以上: {v_over:,.2f} | 1億円未満: {v_under:,.2f} | 差: {diff:+,.2f} | 倍率: {ratio:.2f}倍")