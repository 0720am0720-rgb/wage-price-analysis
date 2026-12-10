
import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

# データ読み込み
df = pd.read_csv("data/processed/wage_price_merged.csv")

# 年月を日付に変換
df["date"] = pd.to_datetime(
    df["year_month"].astype(str),
    format="%Y%m"
)

# グラフのサイズ
plt.figure(figsize=(12, 6))

# 3つの指標を描画
plt.plot(
    df["date"],
    df["nominal_wage_yoy"],
    label="名目賃金上昇率",
    linewidth=2
)

plt.plot(
    df["date"],
    df["real_wage_yoy"],
    label="実質賃金上昇率",
    linewidth=2
)

plt.plot(
    df["date"],
    df["cpi_all_yoy"],
    label="消費者物価指数（総合）",
    linewidth=2
)

# 基準線
plt.axhline(
    y=0,
    linestyle="--",
    linewidth=1
)

# タイトルと軸
plt.title("名目賃金・実質賃金・物価の推移（2019～2026年）")
plt.xlabel("年月")
plt.ylabel("前年同月比（％）")

# 凡例・グリッド
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()

# 保存
plt.savefig(
    "images/wage_price_comparison.png",
    dpi=300
)

plt.close()

print("グラフを保存しました: images/wage_price_comparison.png")