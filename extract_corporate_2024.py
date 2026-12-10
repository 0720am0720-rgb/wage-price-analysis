from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent / "data" / "raw"
configs = [
    ("corporate_1oku_over.csv", 5),
    ("corporate_under_1oku.csv", 8),
]

target_cols = [
    "業種 (金融業、保険業以外の業種)",
    "規模 (金融業、保険業以外の業種)",
    "年  期",
    "売上高(当期末)【百万円】",
    "経常利益(当期末)【百万円】",
    "従業員給与(当期末)【百万円】",
    "期中平均従業員数(当期末)【人】",
    "売上高経常利益率(当期末)【％】",
    "付加価値(当期末)【百万円】",
    "付加価値率(当期末)【％】",
    "従業員一人当付加価値(当期末)【万円】",
]

for filename, header_row in configs:
    filepath = base_dir / filename
    df = pd.read_csv(filepath, encoding="cp932", header=header_row)
    year_col = "年  期"
    years = df[year_col].dropna().astype(str).tolist()
    print("=" * 70)
    print(f"FILE: {filename}")
    print("含まれる年期の末尾5件:", years[-5:])

    row_2024 = df[df[year_col].astype(str).str.strip() == "2024年度"]
    print("2024年度の行数:", len(row_2024))
    if len(row_2024) > 0:
        existing_cols = [c for c in target_cols if c in df.columns]
        print(row_2024[existing_cols].T)