import streamlit as st
import pandas as pd
from pathlib import Path

# ページ設定（認知負荷を下げるシンプルな1カラム構成）
st.set_page_config(
    page_title="賃金・物価構造分析ダッシュボード",
    layout="centered"
)

st.title("賃金は物価上昇に追いついているのか？")
st.caption("出典：厚生労働省・総務省・財務省等 公的統計データに基づく構造分析")

# 分析テーマごとの表示設定（画像パス・CSVパス・戦略インサイト）
ANALYSES = {
    "1. 名目賃金 vs 実質賃金の推移": {
        "image": "images/wage_price_comparison.png",
        "csv": "data/processed/wage_price_merged.csv",
        "finding": "名目賃金は上昇傾向にあるものの、物価上昇（CPI）がそれを上回る局面が続き、実質賃金ベースでは購買力の低下が継続しています。",
        "implication": "【金融・政策視点】家計の可処分所得の目減りは消費性向を抑制するため、単なる給付ではなく持続的な賃上げ原資を生む企業側の生産性向上支援が不可欠です。"
    },
    "2. 賃金と物価のギャップ（実質購買力の推移）": {
        "image": "images/wage_cpi_gap.png",
        "csv": "data/processed/wage_cpi_gap.csv",
        "finding": "物価上昇率と賃金伸び率の乖離（ギャップ）を時系列で可視化すると、インフレ局面での実質所得の押し下げ圧力が明確になります。",
        "implication": "【金融・政策視点】インフレ環境下では現預金の実質価値も目減りするため、家計の資産形成支援（リテール金融戦略）の重要性が増しています。"
    },
    "3. 従業員規模別の賃金改定率（大企業 vs 中小企業）": {
        "image": "images/company_wage_increase_recreated.png",
        "csv": None,
        "finding": "大企業と中小企業の間で賃金改定率に明確な格差が存在し、日本全体の雇用大部分を占める中小企業の賃上げ遅れが平均値を押し下げています。",
        "implication": "【金融・政策視点】地域経済・雇用を支える中堅・中小企業に対する省力化投資融資や事業承継・M&Aによる規模拡大支援がボトルネック解消の鍵となります。"
    },
    "4. 資本金規模別の企業財務構造（2024年比較）": {
        "image": "images/corporate_2024_comparison.png",
        "csv": None,
        "finding": "資本金規模が小さい企業ほど利益率や内部留保の厚みに制約があり、人件費の継続的な引き上げに対する財務的な耐性が限定的です。",
        "implication": "【金融・政策視点】財務体力の乏しい企業に対しては、単なる金利優遇だけでなく、販路開拓やDX導入伴走などの本業支援型ファイナンスが求められます。"
    },
    "5. 価格転嫁の進展状況": {
        "image": "images/price_pass_through.png",
        "csv": "data/processed/price_pass_through.csv",
        "finding": "コスト上昇分の販売価格への転嫁は進みつつあるものの、依然として全額転嫁には至らず、特に川下・中小事業者ほど収益圧迫を受けやすい構造があります。",
        "implication": "【金融・政策視点】適正な価格転嫁を促す商習慣の是正（政策介入）と、高付加価値化に向けた設備投資支援の両輪が必要です。"
    }
}

# UX要素：閲覧者が分析の切り口を選択
selected = st.selectbox(
    "確認したい分析トピックを選択してください：",
    list(ANALYSES.keys())
)

item = ANALYSES[selected]

st.subheader(selected)

# グラフの表示
img_path = Path(item["image"])
if img_path.exists():
    st.image(str(img_path), use_container_width=True)
else:
    st.warning(f"画像ファイルが見つかりません: {img_path}")

# 分析結果と戦略的インサイトの構造化表示
st.markdown("### 分析の要点（Fact & Implication）")
st.info(f"**ファクト：** {item['finding']}\n\n**戦略・政策インサイト：** {item['implication']}")

# 加工済みデータの確認用エクスパンダー（認知負荷を抑えつつ透明性を担保）
if item["csv"] and Path(item["csv"]).exists():
    with st.expander("集計済みデータ（CSV）を確認する"):
        df = pd.read_csv(item["csv"])
        st.dataframe(df, use_container_width=True)