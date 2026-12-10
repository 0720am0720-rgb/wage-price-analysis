
import pandas as pd
import matplotlib.pyplot as plt

# 日本語表示設定
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

# データ読み込み
df = pd.read_csv("data/processed/cpi_monthly_analysis.csv")

# 前年比が計算できているデータだけ使用
df = df.dropna(subset=["cpi_all_yoy", "cpi_ex_fresh_yoy"]).copy()

# 年月を日付型に変換
df["year_month"] = df["year_month"].astype(str)
df["date"] = pd.to_datetime(df["year_month"], format="%Y%m")

# グラフ作成
plt.figure(figsize=(12, 6))

plt.plot(
    df["date"],
    df["cpi_all_yoy"],
    label="CPI 総合",
    linewidth=2
)

plt.plot(
    df["date"],
    df["cpi_ex_fresh_yoy"],
    label="CPI 生鮮食品を除く総合",
    linewidth=2
)

plt.axhline(0, color="gray", linestyle="--", linewidth=1)

plt.title("消費者物価指数の前年同月比（2020～2026年）")
plt.xlabel("年月")
plt.ylabel("前年同月比（％）")

plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# 保存
plt.savefig("images/cpi_yoy.png", dpi=300)

plt.close()
