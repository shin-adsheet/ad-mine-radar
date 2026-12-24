# 更新の記録

## 2026-12-24.1
- TikTok「Smart+ キャンペーン」：説明（why）に、トラフィック目的の Smart+ キャンペーンでも対象のすべてのプレースメント（TikTok と、提供している市場では Lemon8・TikTok Ad Network（旧 Pangle））がデフォルトで含まれ、プレースメントを選べないこと、アップグレード後の Smart+ で新しく作る販売・リード獲得・アプリ プロモーションのキャンペーンも自動プレースメントがデフォルトであることを追記。これまでの「Smart+キャンペーンでは手動のプレースメント選択に対応しておらず」は、出典（About Smart+ Web Campaigns）に合わせて「Smart+ Web キャンペーンでは」に改めた
- 同じルールの止め方（fix）に、アップグレード後の Smart+ でプレースメントを編集できるキャンペーンでは英語表示で鉛筆アイコンから［Select placement］を選んで含めるプレースメントだけを選ぶこと（ブランドセーフティは別の［Brand Safety］の欄）、トラフィック目的の Smart+ はプレースメントを選べないため TikTok Ad Network などを避けたい場合は「Smart+キャンペーン」のトグルをオンにせずに作ることを追記。公式：About Smart+ Traffic Campaigns（英語版、最終更新 2026年10月）、About Placement for your upgraded Smart+ experience（英語版、最終更新 2026年9月）
- TikTok「TikTok Ad Network（旧 Pangle）」：止め方（fix）に、Smart+ キャンペーンでは外せない場合があること（トラフィック目的の Smart+ では選択に非対応）と、その場合は Smart+ をオンにせずに作ることを追記し、出典に About Smart+ Traffic Campaigns（英語版）を追加
- 検出の文言（patterns）、id、デフォルトの判断は変更なし。日本語版の公式ヘルプは見つからず、［Select placement］［Brand Safety］の日本語の表示名は未確認のため pending/2026-12-24.md の2 に回した

## 2026-12-23.1
- Google「テキストのカスタマイズ（旧 自動作成アセット）」：止め方（fix）に、設定をオンのままで AI が作った文だけを消す方法を追加。検索キャンペーンでは英語表示の［Campaigns］メニュー >［Assets］で「Added by: Google AI」に絞り込み、チェックを入れて［Remove］でまとめて削除できる（削除したアセットは元に戻せない）。公式：Turn text customization on or off in Search campaigns（英語版）
- 同じ fix に、P-MAX でテキストのカスタマイズをオフにすると、作られたアセットは「Removed」と表示されて配信されなくなることを追記（公式：Controlling text customization in Performance Max campaigns（英語版））
- 検出の文言（patterns）、id、デフォルトでオンの判断は変更なし。12月22日に PPC Land が報じた新しい公式ヘルプ「Remove Google AI-generated assets」（英語表示の「Associations」のレポートから、検索・P-MAX の AI 生成アセットをまとめて削除。PPC Land の記事による）は本文を読めなかったため、P-MAX のまとめて削除の手順と日本語の表示名は pending/2026-12-23.md の1 に回した

## 2026-12-21.1
- Google「動画拡張（縦向き・短尺の自動作成）」：P-MAX の止め方を追加。英語表示ではキャンペーン設定の［Asset optimization］で［Video］を選び「Enhancement」のチェックを外す（新規作成時も「Asset optimization」の［Video］のプルダウンで同じ）。公式：About Performance Max video automation（英語版）、About video enhancements（英語版）
- 同ルールの説明（why）に、P-MAX の動画拡張には英語のアカウント・アセットに限り AI がナレーション（voice-over）を作って音声のない動画に付ける機能も含まれること、今のところ P-MAX のみであることを追記（公式：About video enhancements の英語版）。ナレーションが P-MAX でデフォルトでオンかは公式ヘルプに明記がないため、「デフォルトでオン」とは書いていない（pending/2026-12-21.md の1）
- 検出の文言（patterns）、id、デフォルトの判断は変更なし。英語の「Enhancement」は1語で、ほかの表示に誤って反応するため検出には入れていない

## 2026-12-20.1
- Google「ビュースルー コンバージョンの最適化（デマンド ジェネレーション）」：止め方（fix）の英語表示を訂正。これまでの「［Conversions Optimization］」は英語版の公式ヘルプにない表記だったため、公式ヘルプの手順どおり「［View-through conversion optimization］のプルダウンを開き、「Include view-through conversions」のチェックを外して［Save］」に改めた（公式：About view-through conversion optimized bidding for Demand Gen campaigns の英語版）。英語版の出典の説明にも止め方を追記
- 検出の文言（patterns）、デフォルトでオンの判断、日本語表示の止め方（［コンバージョン最適化］のプルダウン。日本語版の公式ヘルプの表記）は変更なし

## 2026-12-15.1
- Google「動画の自動生成（P-MAX）」を「動画の自動生成（P-MAX・デマンド ジェネレーション）」に改め、デマンド ジェネレーションの自動生成動画広告を説明・止め方・出典に追加（公式：デマンド ジェネレーションのクリエイティブに関する拡張機能と生成 AI ツールについて（日本語版・英語版）。自動生成動画広告は新しいキャンペーンでデフォルトで有効。シングル イメージ広告の作成画面で［メディア］カードの下部「アセットの最適化」にある［動画］のチェックボックスがデフォルトでオン）。id は g-auto-video のまま
- 検出の文言（patterns）は変更なし。画面の文言が「動画」だけで短く、ほかの表示に誤って反応するため。12月12日から pending にあった候補を、日本語版の公式ヘルプで確認できたため反映

## 2026-12-13.1
- Google「ビュースルー コンバージョンの最適化（デマンド ジェネレーション）」を追加（公式：デマンド ジェネレーション キャンペーンのビュースルー コンバージョン最適化入札戦略について（日本語版・英語版）。新しく作成したデマンド ジェネレーション キャンペーンではデフォルトで有効。対象は YouTube・ディスプレイ・Discover フィードの動画アセットのみ、オープンベータ）。検出は［コンバージョン最適化］のチェックボックス「ビュースルー コンバージョンを含める」と英語表示の「Include view-through conversions」。日本語の表示名は日本語版の公式ヘルプの表記（AI 翻訳を含む場合ありとの注記つき）による。11月30日から pending にあった候補を、公式ヘルプで確認できたため移した

## 2026-12-12.1
- Google「動画拡張（縦向き・短尺の自動作成）」：デマンド ジェネレーションの［Media］カードの英語表示のチェックボックス「Get vertical and square versions of your videos」「Get shorter versions of your videos」を検出に追加（公式：About creative enhancements and generative AI tools in Demand Gen の英語版（オーストラリア）。どちらもデフォルトで選択済み）。日本語表示の「縦向きバージョンとスクエア バージョンの動画を入手する」「動画の短いバージョンを生成する」に対応する英語の画面にも反応するように

## 2026-12-09.1
- TikTok「スマート興味・行動ターゲティング」を追加（公式：スマートターゲティングの使用方法／スマートターゲティングについて（日本語版）、How to Use Smart Targeting（英語版）。初期設定でオンで、広告セットで興味＆行動を選ぶとトグルが自動でオンになる。成果が上がりそうな場合は指定した興味＆行動以外の人にも配信）。検出は日本語の「スマート興味・行動ターゲティング」と英語表示の「Smart Interest & Behavior」

## 2026-12-07.1
- TikTok「Smart+ キャンペーン」：販売目的で誘導先をウェブサイトにした新しいキャンペーンでは「Smart+キャンペーン」のトグルがデフォルトでオンになっている場合があること、Smart+キャンペーンは自動プレースメントのみで手動選択できないことを、why・fix・出典に追加（公式：About Smart+ Web Campaigns の日本語版）。検出の文言（patterns）は変更なし

## 2026-12-06.1
- Google「動画拡張（縦向き・短尺の自動作成）」：動画キャンペーンのチェックボックス「縦向きバージョンの動画を入手する」（英語表示「Get vertical versions of your videos」）を検出に追加（公式：動画拡張について／About video enhancements。新しい動画キャンペーンではデフォルトでオン）。既存の表示名「縦向きバージョンとスクエア バージョンの動画を入手する」と表記が違う画面にも反応するように。日本語の表示名は日本語版の公式ヘルプの表記（AI 翻訳を含む場合ありとの注記つき）による

## 2026-12-05.1
- Google「LP上の問い合わせバナー（検索広告：Featured actions）」を追加（公式：About featured actions (beta)。対象のキャンペーンではデフォルトでオン。連絡系のコンバージョン アクションで入札していて、Google タグのウェブサイト通話トラッキングを使っていないキャンペーンが対象。Google 検索アプリ内で開いた LP の上部に Google のバナーを表示）。日本語画面の表示名は公式で確認できていないため、検出は英語表示の「Featured actions」のみ。ベータで一部の広告主のみ

## 2026-12-03.1
- Google「動画拡張（縦向き・短尺の自動作成）」：英語画面の表示名「Shorter videos」「Resized videos」を検出に追加（公式：About creative enhancements and generative AI tools in Demand Gen の英語版。新しいキャンペーンの［Creative optimizations］カードでデフォルトでチェック済み）
- Google「ランディング ページのスクリーンショット（デマンド ジェネレーション）」：英語画面の表示名「Landing page previews」を検出に追加（同上）

## 2026-12-02.1
- TikTok「キーワードの自動追加（検索広告キャンペーン：Automated keywords）」を追加（公式：About Automated Keywords for Search Ads campaigns。中小規模の広告主のアカウントではデフォルトでオン、キーアカウントではオフ。検索広告キャンペーンは日本ではトラフィック目的で提供）。日本語画面の表示名は公式で確認できていないため、検出は英語表示の「Automated keywords」のみ

## 2026-11-30.2
- Google「他チャネルの動画の自動追加（P-MAX：Sourced videos）」を追加（公式：About sourced videos in Performance Max campaigns。新しいキャンペーンでデフォルト有効、手動でオンにしていない既存キャンペーンでも有効になっている場合あり）。日本語画面の表示名は公式で確認できていないため、検出は英語表示の「Sourced videos」のみ

## 2026-11-30.1
- Google「ランディングページ画像」（スペースなし表記）にも反応するよう追加

## 2026-11-29.1
- Google「ランディング ページのスクリーンショット（デマンド ジェネレーション）」を追加（公式：デマンド ジェネレーションのクリエイティブ拡張機能。新しいキャンペーンでデフォルト有効）
- Google「画像拡張（デマンド ジェネレーション：アダプティブ レイアウト・アニメーション画像）」を追加（同上。新しいキャンペーンでデフォルトでオン）
- TikTok「クリエイティブ強化（AI自動強化）」：TikTok 公式ヘルプでデフォルトでオンと確認し、evidence を official に変更。英語表示の「Ad enhancements and display options」を検出に追加

## 2026-11-28.2
- Google「AI 最大化設定（AI Max）」：エディタ 2.14 の新規検索キャンペーンで初期オンになる点を、X の報告から公式（Google 広告エディタ 2.14 リリースノート）での確認に更新
- Google「テキストのカスタマイズ」「最終ページ URL の拡張」：エディタ 2.14 で新しく作る検索キャンペーンでは最初から有効になる旨と公式出典を追加

## 2026-11-28.1
- Google キャンペーン設定の「インテント マッチ キーワード」を追加（公式：AI 最大化設定のドキュメント）

## 2026-11-27.4
- Meta 配置の編集画面の音楽スイッチ（音楽をオンにすると…）の状態を読むよう追加

## 2026-11-27.3
- Meta 配置の編集画面「音楽（AI生成音楽を含む）が自動的に適用」を追加
- Meta「メディアのスタイル、フォーマット…テキストが調整されることがあります」のお知らせを追加

## 2026-11-27.2
- Meta「パフォーマンスの改善が見込める場合、メディアは対応する他の配置でも配信」のお知らせを「把握しておく」として追加（実画面で確認）

## 2026-11-27.1
- Meta「Advantage+ クリエイティブの動画生成」の提案文（生成された動画を追加して）に反応するよう追加

## 2026-11-19.2
- 配信開始。拡張機能 v1.8.3 に内蔵のリスト（61件）と同じ内容
