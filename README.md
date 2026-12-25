# ADマインレーダー 地雷リスト配信

Chrome拡張「ADマインレーダー」が6時間ごとに読み込む地雷リスト（`rules.json`）の配信元です。

- `rules.json`：配信中のリスト。拡張機能はここを読み込みます（データのみ。プログラムは配信しません）
- `pending/`：Xなどで報告されたが、公式ヘルプでまだ確かめられていない候補。確認後に `rules.json` へ移します
- `CHANGELOG.md`：更新の記録

更新の決まり
- 毎日の自動更新では、公式ヘルプで確かめられた変更だけを `rules.json` に入れる
- X などの報告だけのものは、画面の写しがあり、人が確認したときだけ、`evidence` を `report` にして入れる
- `version` は `YYYY-MM-DD.N` 形式で、必ず前より大きくする
- 既存のルールの `id` は変えない

ルールの項目（`rules.json` の `note` にも同じ説明があります）
- 見つけるための項目：`patterns`（画面の文字）、`mode`、`unknown`、`maxExtra`、`urlIncludes`、`strictPatterns`・`avoidNear`（短い言葉の誤反応を防ぐ）
- 画面に出す短い項目：`headline`（何が起きるか。全角20字まで）、`where`（どこ。「画面 ＞ 欄」）、`initial`（初期状態。確認できたときだけ）、`steps`（止める手順を2〜4個）、`added`（リストに加えた日）
- くわしい説明：`what`、`why`、`fix`、`keep`、`stance`、`evidence`、`sources`
- 新しいルールには `headline`・`where`・`steps`・`added` を必ず付ける（ないときは、拡張機能が `name`・`fix` から作って表示する）

制作：Shin（[@Shin_Adg](https://x.com/Shin_Adg)）
