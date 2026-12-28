# lucky-signage
## 乗務員向けコンテンツ（3画面用）
- `demand/` 需要カレンダー：`demand/data.json` を書き換えて `python3 demand/build.py`（毎晩の自動更新で実行）
- `weather/` 天気：`weather/data.json` を書き換えて `python3 weather/build.py`（毎晩の自動更新で実行）
- `phrase/` 今日の接客ワード：`phrase/pool.json` の14日分をページ側で日替わり表示。追加は pool.json に足して `python3 phrase/build.py`
- `health/` 今月の健康（30秒・2枚）。1〜12月分をページ側で毎月1日に自動切り替え。`?month=7` で各月を確認できる
- `stretch/` 休憩中のストレッチ（45秒・3枚、線画の動きつき）。依頼があったときに差し替え
- 警告帯：1画面用の window.WX_ALERT を info3/build.py が alert.json に書き出し、各ページが読む（tools/alert.py）
- 共通部品は `tools/`（template.html・mk.py・theme.py）。見え方は tools/theme.py のページ名ごとの設定
