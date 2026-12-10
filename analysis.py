import pandas as pd
import matplotlib.pyplot as plt
# グラフの日本語表示設定
plt.rcParams["font.family"] = "Meiryo"
plt.rcParams["axes.unicode_minus"] = False

file_path = "data/raw/company_wage_increase.csv"

# 最初の7行を読み飛ばして統計表を読み込む
df = pd.read_csv(
    file_path,
    encoding="cp932",
    skiprows=7
)

# データの規模を確認
print("データの行数・列数:")
print(df.shape)

# 列名を確認
print("\n列名:")
print(df.columns.tolist())

# 最初の20行を確認
print("\nデータの先頭20行:")
print(df.iloc[:20, :6].to_string(index=False))

# 企業規模の分類を確認する
print("\n企業規模の分類:")
print(df.iloc[:, 1].dropna().unique())

# 企業規模計以外のデータを確認する
print("\n企業規模計以外のデータ:")
size_data = df[df.iloc[:, 1] != "企業規模計"]

print(
    size_data.iloc[:, :6]
    .head(30)
    .to_string(index=False)
)

# 企業規模別の賃金改定率を抽出する
# 産業全体・労働組合計に限定する
size_comparison = df[
    (df.iloc[:, 0] == "労働組合計") &
    (df.iloc[:, 2] == "調査産業計")
].copy()

# 必要な列だけを表示する
result = size_comparison.iloc[:, [1, 4, 5]].copy()

result.columns = [
    "企業規模",
    "賃金改定率（％）",
    "企業数"
]

print("\n企業規模別の賃金改定率:")
print(result.to_string(index=False))

# 価格転嫁率データの読み込み
price_df = pd.read_csv("data/processed/price_pass_through.csv")

print("\n価格転嫁率の推移:")
print(price_df.to_string(index=False))


# 価格転嫁率の比較グラフ
x = range(len(price_df))
width = 0.35

plt.figure(figsize=(9, 5))

plt.bar(
    [i - width / 2 for i in x],
    price_df["2025年3月"],
    width=width,
    label="2025年3月"
)

plt.bar(
    [i + width / 2 for i in x],
    price_df["2025年9月"],
    width=width,
    label="2025年9月"
)

plt.xticks(x, price_df["費用項目"])
plt.ylabel("価格転嫁率（％）")
plt.xlabel("費用項目")
plt.title("費用項目別の価格転嫁率")
plt.ylim(0, 70)
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig("images/price_pass_through.png")
plt.show()
