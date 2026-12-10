import pandas as pd
import matplotlib.pyplot as plt

# 日本語フォントの設定
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

# データ読み込み
df = pd.read_csv("data/processed/wage_cpi_gap.csv")

# 年月を日付に変換
df["date"] = pd.to_datetime(
    df["year_month"].astype(str),
    format="%Y%m"
)

# グラフ作成
plt.figure(figsize=(12, 6))

plt.plot(
    df["date"],
    df["wage_cpi_gap"],
    label="名目賃金前年比 − CPI総合前年比",
    linewidth=2
)

# 0%の基準線
plt.axhline(
    y=0,
    color="black",
    linestyle="--",
    linewidth=1
)

plt.title("名目賃金と物価の上昇率の差（2020～2026年）")
plt.xlabel("年")
plt.ylabel("上昇率の差（ポイント）")

plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# 保存
plt.savefig(
    "images/wage_cpi_gap.png",
    dpi=300
)

plt.close()

print("グラフを保存しました: images/wage_cpi_gap.png")
