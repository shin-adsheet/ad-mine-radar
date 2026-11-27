# ADマインレーダー 地雷リスト配信

Chrome拡張「ADマインレーダー」が6時間ごとに読み込む地雷リスト（`rules.json`）の配信元です。

- `rules.json`：配信中のリスト。拡張機能はここを読み込みます（データのみ。プログラムは配信しません）
- `pending/`：Xなどで報告されたが、公式ヘルプでまだ確かめられていない候補。確認後に `rules.json` へ移します
- `CHANGELOG.md`：更新の記録

更新の決まり
- 公式ヘルプで確かめられた変更だけを `rules.json` に入れる
- `version` は `YYYY-MM-DD.N` 形式で、必ず前より大きくする
- 既存のルールの `id` は変えない

制作：Shin（[@Shin_Adg](https://x.com/Shin_Adg)）
