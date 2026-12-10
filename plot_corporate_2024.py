from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# 日本語フォント設定（Windows環境向け）
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

base_dir = Path(__file__).resolve().parent
data_dir = base_dir / "data" / "raw"
out_path = base_dir / "images" / "corporate_2024_comparison.png"
out_path.parent.mkdir(parents=True, exist_ok=True)

targets = [
    ("1億円以上", "corporate_1oku_over.csv", 5),
    ("1億円未満", "corporate_under_1oku.csv", 8),
]

industry_col = "業種 (金融業、保険業以外の業種)"
scale_col = "規模 (金融業、保険業以外の業種)"
period_col = "年  期"

value_cols = [
    "売上高(当期末)【百万円】",
    "経常利益(当期末)【百万円】",
    "従業員給与(当期末)【百万円】",
    "期中平均従業員数(当期末)【人】",
    "売上高経常利益率(当期末)【％】",
    "付加価値(当期末)【百万円】",
    "付加価値率(当期末)【％】",
    "従業員一人当付加価値(当期末)【万円】",
]

records = {}
for label, filename, header_row in targets:
    filepath = data_dir / filename
    df = pd.read_csv(filepath, encoding="cp932", header=header_row)

    filtered = df[
        (df[period_col].astype(str).str.strip() == "2024年度")
        & (df[industry_col].astype(str).str.strip() == "全産業（除く金融保険業）")
    ]
    if len(filtered) != 1:
        raise ValueError(f"{filename} の抽出行数が1行ではありません: {len(filtered)}")

    rec = filtered.iloc[0]
    nums = {
        col: float(pd.to_numeric(str(rec[col]).replace(",", "").strip(), errors="raise"))
        for col in value_cols
    }
    nums["従業員1人当たり給与（算出）【万円】"] = (
        nums["従業員給与(当期末)【百万円】"] * 100.0 / nums["期中平均従業員数(当期末)【人】"]
    )
    nums["従業員1人当たり付加価値（算出検算）【万円】"] = (
        nums["付加価値(当期末)【百万円】"] * 100.0 / nums["期中平均従業員数(当期末)【人】"]
    )
    nums["付加価値に占める従業員給与比率（算出）【％】"] = (
        nums["従業員給与(当期末)【百万円】"] / nums["付加価値(当期末)【百万円】"] * 100.0
    )
    records[label] = nums

metrics_df = pd.DataFrame(records)
metrics_df["差（1億円以上 - 1億円未満）"] = metrics_df["1億円以上"] - metrics_df["1億円未満"]
metrics_df["倍率（1億円以上 / 1億円未満）"] = metrics_df["1億円以上"] / metrics_df["1億円未満"]

print("=== 2024年度 算出指標（全産業・除く金融保険業）===")
for name, r in metrics_df.iterrows():
    print(
        f"{name}: 1億円以上={r['1億円以上']:,.2f} | "
        f"1億円未満={r['1億円未満']:,.2f} | "
        f"差={r['差（1億円以上 - 1億円未満）']:+,.2f} | "
        f"倍率={r['倍率（1億円以上 / 1億円未満）']:.2f}倍"
    )

labels = ["1億円以上", "1億円未満"]
colors = ["#2b5c8f", "#8faadc"]

profit_margin = [
    records["1億円以上"]["売上高経常利益率(当期末)【％】"],
    records["1億円未満"]["売上高経常利益率(当期末)【％】"],
]
va_per_emp = [
    records["1億円以上"]["従業員一人当付加価値(当期末)【万円】"],
    records["1億円未満"]["従業員一人当付加価値(当期末)【万円】"],
]
wage_per_emp = [
    records["1億円以上"]["従業員1人当たり給与（算出）【万円】"],
    records["1億円未満"]["従業員1人当たり給与（算出）【万円】"],
]

fig, axes = plt.subplots(1, 3, figsize=(15, 5.2))
fig.suptitle(
    "2024年度 資本金規模別の収益性・付加価値・給与水準（全産業・除く金融保険業）",
    fontsize=14,
    fontweight="bold",
    y=0.98,
)

# 1. 売上高経常利益率
bars0 = axes[0].bar(labels, profit_margin, color=colors, width=0.52)
axes[0].set_title("売上高経常利益率（％）", fontsize=11, fontweight="bold", pad=12)
axes[0].set_ylim(0, max(profit_margin) * 1.25)
axes[0].grid(axis="y", linestyle="--", alpha=0.4)
axes[0].set_axisbelow(True)
axes[0].spines["top"].set_visible(False)
axes[0].spines["right"].set_visible(False)
for bar, val in zip(bars0, profit_margin):
    axes[0].text(
        bar.get_x() + bar.get_width() / 2,
        val + max(profit_margin) * 0.03,
        f"{val:.1f}%",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )

# 2. 従業員1人当たり付加価値
bars1 = axes[1].bar(labels, va_per_emp, color=colors, width=0.52)
axes[1].set_title("従業員1人当たり付加価値（万円）", fontsize=11, fontweight="bold", pad=12)
axes[1].set_ylim(0, max(va_per_emp) * 1.2)
axes[1].grid(axis="y", linestyle="--", alpha=0.4)
axes[1].set_axisbelow(True)
axes[1].spines["top"].set_visible(False)
axes[1].spines["right"].set_visible(False)
for bar, val in zip(bars1, va_per_emp):
    axes[1].text(
        bar.get_x() + bar.get_width() / 2,
        val + max(va_per_emp) * 0.03,
        f"{val:,.0f}万円",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )

# 3. 従業員1人当たり給与（算出）
bars2 = axes[2].bar(labels, wage_per_emp, color=colors, width=0.52)
axes[2].set_title("従業員1人当たり給与（万円・算出）", fontsize=11, fontweight="bold", pad=12)
axes[2].set_ylim(0, max(wage_per_emp) * 1.2)
axes[2].grid(axis="y", linestyle="--", alpha=0.4)
axes[2].set_axisbelow(True)
axes[2].spines["top"].set_visible(False)
axes[2].spines["right"].set_visible(False)
for bar, val in zip(bars2, wage_per_emp):
    axes[2].text(
        bar.get_x() + bar.get_width() / 2,
        val + max(wage_per_emp) * 0.03,
        f"{val:,.1f}万円",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )

fig.text(
    0.01,
    0.01,
    "出典：財務省「法人企業統計調査」時系列データ（2024年度・原数値）。"
    "従業員1人当たり給与は「従業員給与(当期末)【百万円】×100÷期中平均従業員数(当期末)【人】」で算出（賞与・福利厚生費は別項目）。",
    fontsize=8.5,
    color="#444444",
)

plt.tight_layout(rect=[0, 0.04, 1, 0.92])
plt.savefig(out_path, dpi=200)
plt.close(fig)

print(f"SAVED: {out_path} EXISTS: {out_path.exists()}")