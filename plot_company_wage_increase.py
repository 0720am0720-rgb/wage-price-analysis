import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

plt.rcParams["font.family"] = "Meiryo"

# ファイルパス
input_file = Path("data/raw/company_wage_increase.csv")
output_file = Path("images/company_wage_increase_recreated.png")

# CSV読み込み（冒頭7行は説明文のため除外）
df = pd.read_csv(
    input_file,
    encoding="cp932",
    skiprows=7
)

# 労働組合計・調査産業計に絞り込む
result = df[
    (df["Unnamed: 0"] == "労働組合計") &
    (df["Unnamed: 2"] == "調査産業計")
][
    [
        "Unnamed: 1",
        "１人平均賃金の改定率(単純平均)"
    ]
].copy()

# 企業規模計を除外
result = result[result["Unnamed: 1"] != "企業規模計"]

# 表示順を指定
order = [
    "5,000人以上",
    "1,000～4,999人",
    "300～999人",
    "100～299人"
]

# CSVから抽出したデータの全角数字を半角数字に変換
size_label_map = {
    "５，０００人以上": "5,000人以上",
    "１，０００～４，９９９人": "1,000～4,999人",
    "３００～９９９人": "300～999人",
    "１００～２９９人": "100～299人"
}

result["Unnamed: 1"] = result["Unnamed: 1"].replace(size_label_map)

# 表示順に並べ替え
result["Unnamed: 1"] = pd.Categorical(
    result["Unnamed: 1"],
    categories=order,
    ordered=True
)

result = result.sort_values("Unnamed: 1")

# 数値を取得
company_sizes = result["Unnamed: 1"].astype(str)

wage_rates = pd.to_numeric(
    result["１人平均賃金の改定率(単純平均)"],
    errors="coerce"
)

# グラフ描画
plt.figure(figsize=(10, 6))

bars = plt.bar(
    company_sizes,
    wage_rates
)

plt.title("従業員規模別の1人平均賃金改定率（2025年・単純平均）")
plt.xlabel("企業規模（従業員数）")
plt.ylabel("賃金改定率（％）")

plt.ylim(0, 6)
plt.grid(axis="y", alpha=0.3)

# 棒の上に数値を表示
for bar, rate in zip(bars, wage_rates):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.1,
        f"{rate:.1f}%",
        ha="center"
    )

plt.tight_layout()

# 保存
output_file.parent.mkdir(exist_ok=True)
plt.savefig(output_file, dpi=300, bbox_inches="tight")
plt.close()

print(f"グラフを保存しました: {output_file}")
