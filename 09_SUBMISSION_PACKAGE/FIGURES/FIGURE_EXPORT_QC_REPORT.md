# FIGURE_EXPORT_QC_REPORT

Summary Codec v0.1.0 投稿図版（Main Figures 1–6、Extended Data Figs 1–3）の体裁修正と PNG / SVG / TIFF 3形式出力の QC 記録。

## 1. 対象図と出力形式

| 図 | PNG | SVG | TIFF | 仕上がりサイズ |
|---|---|---|---|---|
| Figure 1 | ✓ | ✓ | ✓ | 180 × 76 mm |
| Figure 2 | ✓ | ✓ | ✓ | 180 × 64 mm |
| Figure 3 | ✓ | ✓ | ✓ | 140 × 82 mm |
| Figure 4 | ✓ | ✓ | ✓ | 180 × 64 mm |
| Figure 5 | ✓ | ✓ | ✓ | 180 × 70 mm |
| Figure 6 | ✓ | ✓ | ✓ | 140 × 62 mm |
| Extended Data Fig. 1 | ✓ | ✓（新規） | ✓（新規） | 180 × 56 mm |
| Extended Data Fig. 2 | ✓ | ✓（新規） | ✓（新規） | 89 × 58 mm |
| Extended Data Fig. 3 | ✓（新規） | ✓ | ✓（新規） | 180 × 86 mm |

27 ファイル（9 図 × 3 形式）。生成元：`FIGURES/make_figures.py`（Main）、`EXTENDED_DATA/make_extended_data.py`（Extended Data）、共通ヘルパー `FIGURES/figkit.py`。

| ファイル | 形式 | bytes | SHA-256 |
|---|---|---|---|
| `Figure_1.png` | 2125×897 px, 300 dpi, RGB | 130,443 | `c7a9f2eb90d61e1d…` |
| `Figure_1.svg` | vector, editable <text> | 16,580 | `cb8ee9825e178bac…` |
| `Figure_1.tiff` | 4251×1795 px, 600 dpi, RGB, LZW | 525,390 | `2e839b5663bb8d20…` |
| `Figure_2.png` | 2125×755 px, 300 dpi, RGB | 123,804 | `83591cbc9263259e…` |
| `Figure_2.svg` | vector, editable <text> | 16,762 | `eaea85f206cef815…` |
| `Figure_2.tiff` | 4251×1511 px, 600 dpi, RGB, LZW | 472,964 | `f4524acb7cb33956…` |
| `Figure_3.png` | 1653×968 px, 300 dpi, RGB | 97,896 | `72e49f538123582e…` |
| `Figure_3.svg` | vector, editable <text> | 8,756 | `3dae667c7d3eda2c…` |
| `Figure_3.tiff` | 3307×1937 px, 600 dpi, RGB, LZW | 413,842 | `c7f646a77745f2b9…` |
| `Figure_4.png` | 2125×755 px, 300 dpi, RGB | 100,271 | `a7b93d34cbca3fd5…` |
| `Figure_4.svg` | vector, editable <text> | 30,503 | `718b3847e97ffdbc…` |
| `Figure_4.tiff` | 4251×1511 px, 600 dpi, RGB, LZW | 455,380 | `e290b368f3d57442…` |
| `Figure_5.png` | 2125×826 px, 300 dpi, RGB | 103,270 | `878ac91285686f28…` |
| `Figure_5.svg` | vector, editable <text> | 22,478 | `b74b9a031eefafad…` |
| `Figure_5.tiff` | 4251×1653 px, 600 dpi, RGB, LZW | 442,972 | `79d49bcf14ea238d…` |
| `Figure_6.png` | 1653×732 px, 300 dpi, RGB | 123,945 | `3eb182b4ad77a34f…` |
| `Figure_6.svg` | vector, editable <text> | 6,454 | `31073ae24f3ed885…` |
| `Figure_6.tiff` | 3307×1464 px, 600 dpi, RGB, LZW | 511,096 | `4f171fce2f7e6bb6…` |
| `Extended_Data_Fig1_benchmarks.png` | 2125×661 px, 300 dpi, RGB | 46,033 | `a3676d2c2407f397…` |
| `Extended_Data_Fig1_benchmarks.svg` | vector, editable <text> | 21,224 | `d839c9c304964176…` |
| `Extended_Data_Fig1_benchmarks.tiff` | 4251×1322 px, 600 dpi, RGB, LZW | 266,022 | `af532a0251088f60…` |
| `Extended_Data_Fig2_resave.png` | 1051×685 px, 300 dpi, RGB | 27,307 | `468c1ebb49581583…` |
| `Extended_Data_Fig2_resave.svg` | vector, editable <text> | 8,983 | `f798895313f20ee8…` |
| `Extended_Data_Fig2_resave.tiff` | 2102×1370 px, 600 dpi, RGB, LZW | 156,112 | `fd02aa9e9e13b706…` |
| `Extended_Data_Fig3_C2PA_complementarity.png` | 2125×1015 px, 300 dpi, RGB | 220,986 | `f09defd2b4d6fe7d…` |
| `Extended_Data_Fig3_C2PA_complementarity.svg` | vector, editable <text> | 9,866 | `8eecf08c30243991…` |
| `Extended_Data_Fig3_C2PA_complementarity.tiff` | 4251×2031 px, 600 dpi, RGB, LZW | 961,488 | `3203169ce1b8ab0a…` |

## 2. 出力仕様

- 3形式とも同じ matplotlib Figure オブジェクトから出力（SVG → PNG 300 dpi → TIFF 600 dpi）。panel label・凡例・文字の位置は形式間で同一。
- フォント：Nimbus Sans（Helvetica 互換の sans-serif）。Nimbus Sans にない ✓ ✗ のみ DejaVu Sans。SVG の font-family は `'Nimbus Sans', Helvetica, Arial, 'Liberation Sans', 'DejaVu Sans', sans-serif`。
- 文字サイズ：全図の全テキストを 7 pt に統一（Nature final artwork guide：最大 7 pt、最小 5 pt）。
- 仕上がりサイズで作図（幅 180 mm／140 mm／89 mm）。
- SVG：文字はアウトライン化せず `<text>` 要素のまま（編集可能）。`xml:space="preserve"` で連続スペースを保持。
- PNG：300 dpi、RGB。TIFF：600 dpi、RGB、LZW 圧縮。

## 3. 文字重なり・はみ出しの修正

旧図（修正前の `make_figures.py` を実行して得た図）に対し、自動検査（`figkit.layout_qc`：文字同士、文字と図形の縁、文字と線・矢印、凡例とデータ、図の外枠との余白、5–7 pt 外の文字）と目視で検出し、すべて修正した。

| 図 | 検出された問題（修正前） | 修正 |
|---|---|---|
| Figure 1 | 「Envelope in container / SVG metadata · PNG scDC · TIFF tag」が箱からはみ出す。panel label 8 pt | 箱を文字幅から自動計算。panel label 7 pt |
| Figure 2 | panel a の「visual integrity」「displayed values」「prespecified secondary queries」が箱の縁と交差。panel label「c」が y 軸の目盛「10」と重なる | 箱幅を文字幅から計算（階段状の幅の順序は維持）。「c」を a・b と同じ高さ・左余白へ移動 |
| Figure 4 | panel b の値ラベル「70 ms」とタイトル「median encode」が重なる。セル内文字 5 pt | タイトルと軸の間隔を拡大。セル内文字 7 pt |
| Figure 5 | 上部の統計行が図の上端に接する。panel label 8 pt | 上端に余白を確保。panel を下げてタイトルと値ラベルの間隔を確保 |
| Figure 6 | 見出し 7.5 pt（上限超え）。枠の下に大きな余白 | 7 pt に統一。枠の高さを内容に合わせて調整 |
| Extended Data Fig. 1 | 値ラベル（70.0、61.5 など）が棒の上端に接する | 値ラベルを棒の上 1.5 pt に配置 |
| Extended Data Fig. 2 | 凡例が tiff の棒に重なる。x 軸ラベルが縦向き | 凡例を描画領域の上へ移動。x 軸ラベルを横向き |
| Extended Data Fig. 3 | 中央の「shared / integration layer」の箱が左右の箱に重なり、左右の箱の箇条書きと connector の上に乗る | 3つの箱を横に並べて重なりをなくし、connector を箱の間に配置（§5） |

Figure 3 は自動検査で問題が見つからなかった。文字サイズを 7 pt に統一した。

修正後の自動検査：9 図すべてで検出 0 件。

## 4. Figure 2c の位置修正

- 修正前：`ax.text(-0.5, 9.5, "c", transform=ax.transData)`。データ座標に置かれていたため、y 軸の目盛「10」と重なり、a・b より低い位置にあった。
- 修正後：a・b・c とも図の上端から 1 mm の同じ高さ、各パネルの左端（c は y 軸ラベルを含むパネル左端）に、7 pt 太字・左上揃えで配置。
- 全図で panel label を同じ規則（図の上端から 1 mm、パネル左端、7 pt bold、小文字）に統一した（Figure 1、2、4、5）。Figure 3、6、Extended Data Figs 1–3 には元から panel label がない。

## 5. Extended Data Fig. 3 の修正

- 旧版は手書き SVG（760 × 340 px）で、中央の箱（x 245–515）が左の箱（x 30–330）と右の箱（x 430–730）に重なっていた。左右の箱の箇条書きの右側と connector が中央の箱の下に隠れていた。
- 新版は他の図と同じ matplotlib のパイプラインで作図し、3つの箱を重なりなく横に並べた（左 58 mm、中央 52 mm、右 58 mm、間隔 4 mm）。左右の箱と中央の箱を結ぶ connector は箱の間に置いた。
- 文字列は旧版の 23 個のテキストと単語単位で完全一致（自動照合）。色（各箱の塗り・枠・見出しの色）も旧版と同じ。
- 文字サイズは旧版の 11–16 px（仕上がり幅 180 mm で約 5–8 pt）を 7 pt に統一。
- PNG と TIFF は新規、SVG は再生成。

## 6. Extended Data Figs 1, 2 の新規形式

- 旧版は PNG のみで、生成スクリプトがリポジトリになかった。
- 新しい `make_extended_data.py` で元データから作図した。
  - Fig. 1：`03_PHASE1/benchmarks/performance.csv`（84 行）の形式別中央値。値ラベルは旧版と同じ（encode 2.4 / 70.0 / 61.5、decode 0.2 / 0.2 / 0.5、verify 2.4 / 4.6 / 3.3 ms）。
  - Fig. 2：`03_PHASE1/corruption_tests/results.csv` の `condition == re_saved`。png 7（PAYLOAD_MISSING）、svg 7（PARTIALLY_VERIFIABLE）、tiff 7（PAYLOAD_MISSING）で旧版と同じ。色・凡例項目・y 軸目盛（0–7）も旧版と同じ。
- SVG と TIFF を新規追加し、PNG も同じパイプラインで再出力した。

## 7. フォントサイズ調整

| 図 | 修正前のサイズ（pt：個数） | 修正後 |
|---|---|---|
| Figure 1 | 8：2、7：1、6.5：12 | 7：15 |
| Figure 2 | 8：3、7：7、6.5：1、6：24 | 7：35 |
| Figure 3 | 7：2、6.5：2、6：3 | 7：7 |
| Figure 4 | 8：3、7：5、6：37、5：12 | 7：56 |
| Figure 5 | 8：3、7：7、6：37 | 7：44 |
| Figure 6 | 7.5：2、6.5：10 | 7：12 |
| Extended Data Figs 1–3 | 旧生成スクリプトなし（Fig. 3 の旧 SVG は約 5–8 pt 相当） | すべて 7 |

- 7 pt 未満の文字（目盛、凡例、注記、セル内文字など）はすべて 7 pt に拡大した。
- 8 pt と 7.5 pt の文字（panel label と Figure 6 の見出し）は、ガイドの上限に合わせて 7 pt にした。panel label は太字のため区別できる。

## 8. 内容不変の確認

修正前の `make_figures.py` と修正後のスクリプトをそれぞれ実行し、描画内容を自動比較した（`figkit.fingerprint`）。

| 図 | 文字列（目盛・値ラベル含む） | 棒の高さ・色、画像、軸範囲、軸ラベル、タイトル | 箱の色 | 矢印の数 |
|---|---|---|---|---|
| Figure 1 | 一致 | 一致 | 一致 | 10 = 10 |
| Figure 2 | 一致 | 一致 | 一致 | 0 = 0 |
| Figure 3 | 一致 | 一致 | 一致 | 5 = 5 |
| Figure 4 | 一致 | 一致 | 一致 | 0 = 0 |
| Figure 5 | 一致 | 一致 | 一致 | 0 = 0 |
| Figure 6 | 一致 | 一致 | 一致 | 0 = 0 |

- 軸範囲は全パネルで旧版と同じ。目盛の位置も旧版と同じになるよう固定した（Figure 4c の x 軸 0–50、Figure 5c の x 軸 0.0–0.6）。
- Extended Data Figs 1, 2 は元データから再計算した値が旧 PNG の値ラベルと一致することを確認した。Fig. 3 は §5 のとおり文字列が一致。
- panel の数と構成、凡例項目、色分け、図番号、ファイル名は変えていない。Figure legends、Extended Data の本文、原稿、Source Data は変更していない。

## 9. SVG / PNG / TIFF の出力確認

- SVG：9 ファイルすべてが XML として正しく、`<text>` 要素で文字を保持。cairosvg で PNG と同じ画素数に描画して比較し、文字の欠け・ずれ・重なりがないことを目視で確認した。輝度差 64 超の画素は 1.6–4.1 %（アンチエイリアスの差）。
- Figure 4a の 4×3 セルの背景（単色）は旧版と同じく `imshow` による埋め込み画像。それ以外の要素はすべてベクター。
- PNG：300 dpi、RGB。PIL の `verify()` で正常。
- TIFF：600 dpi、RGB、LZW。PIL の `verify()` で正常。PNG を縮小して比較し、内容が一致。
- 同じスクリプトを2回実行して 27 ファイルの SHA-256 が一致（出力は決定的）。

## 10. 最終 QC 判定

| 項目 | 判定 |
|---|---|
| 文字重なりなし | PASS（自動 0 件、目視確認済み） |
| 文字の切れなし | PASS |
| panel label の位置の一貫性 | PASS |
| 凡例の重なりなし | PASS |
| SVG で崩れなし | PASS |
| PNG のにじみなし | PASS（300 dpi） |
| TIFF 正常 | PASS（600 dpi、LZW） |
| panel の内容不変 | PASS |
| figure と legend の対応 | PASS |

**最終判定：PASS**
