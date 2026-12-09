# FIGURE_CHANGELOG

## 内容不変の宣言

この変更は図の体裁（文字サイズ、ラベル位置、凡例位置、余白、箱の大きさ、整列）と出力形式だけを変えたものです。データ、数値、統計値、値ラベル、軸範囲、凡例項目と色分け、panel の数と構成、図番号は変えていません。原稿、Figure legends、Extended Data の本文、Source Data は変更していません。確認方法は `FIGURE_EXPORT_QC_REPORT.md` §8 を参照してください。

## 図ごとの変更

全図共通：
- フォントを Nimbus Sans（Helvetica 互換）にし、全テキストを 7 pt に統一。
- 仕上がりサイズ（mm）で配置し、PNG 300 dpi・TIFF 600 dpi・SVG（編集可能な文字）を同じ Figure から出力。
- panel label を図の上端から 1 mm、各パネルの左端、7 pt 太字に統一。
- 値ラベルを棒の上 1.5 pt に配置（棒との接触を防ぐ）。

| 図 | 変更 |
|---|---|
| Figure 1 | 箱の大きさを文字幅から計算し、envelope の箱のはみ出しを解消。panel b の手順の箱の間隔を統一 |
| Figure 2 | panel label「c」を a・b と同じ高さと規則に移動。panel a の箱幅を文字幅から計算し、文字と縁の交差を解消。panel b の行間を調整 |
| Figure 3 | 文字を 7 pt に統一。箱と矢印の配置を整理 |
| Figure 4 | タイトルと値ラベルの重なりを解消。セル内文字を 5 pt から 7 pt へ。panel c の x 軸目盛を旧版と同じ 10 刻みに固定 |
| Figure 5 | 上部の統計行と図の上端の間に余白。タイトルと値ラベルの間隔を確保。panel c の x 軸目盛を旧版と同じ 0.1 刻みに固定 |
| Figure 6 | 見出しを 7.5 pt から 7 pt へ。枠の高さを内容に合わせて縮小（140 × 76 mm → 140 × 62 mm） |
| Extended Data Fig. 1 | 元データから再作図。値ラベルと棒の接触を解消 |
| Extended Data Fig. 2 | 元データから再作図。凡例を描画領域の上に移動し、棒との重なりを解消。x 軸ラベルを横向きに。幅 89 mm（1段） |
| Extended Data Fig. 3 | 3つの箱を重ならない横並びに再配置。文字列と色は旧版と同じ |

## 新規ファイル

- `FIGURES/Figure_1.tiff` 〜 `FIGURES/Figure_6.tiff`（6 ファイル）
- `EXTENDED_DATA/Extended_Data_Fig1_benchmarks.svg`、`.tiff`
- `EXTENDED_DATA/Extended_Data_Fig2_resave.svg`、`.tiff`
- `EXTENDED_DATA/Extended_Data_Fig3_C2PA_complementarity.png`、`.tiff`
- `FIGURES/figkit.py`（共通の配置・出力・検査ヘルパー）
- `EXTENDED_DATA/make_extended_data.py`（Extended Data Figs 1–3 の生成スクリプト）
- `FIGURES/FIGURE_EXPORT_QC_REPORT.md`、`FIGURES/FIGURE_CHANGELOG.md`

## 再生成した既存ファイル

- `FIGURES/Figure_1.png` 〜 `Figure_6.png`、`Figure_1.svg` 〜 `Figure_6.svg`（12 ファイル）
- `EXTENDED_DATA/Extended_Data_Fig1_benchmarks.png`、`Extended_Data_Fig2_resave.png`、`Extended_Data_Fig3_C2PA_complementarity.svg`
- `FIGURES/make_figures.py`（体裁と出力部分を書き換え。データの読み込みと値は旧版と同じ）

ファイル名は変えていません。`08_GATE3/C2PA_COMPLEMENTARITY_FIGURE.svg` は Gate 3 時点の記録としてそのまま残しています。
