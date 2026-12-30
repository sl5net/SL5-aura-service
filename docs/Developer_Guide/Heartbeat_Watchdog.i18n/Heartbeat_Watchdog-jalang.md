> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# ハートビートウォッチドッグ&インシデントスナップショット

## 目的

Auraのメインプロセスが応答を停止し、後で分析するための診断情報を自動的に保存したときに検出します。

## ハートビートの仕組み

- `aura_engine.py` は、現在の Unix のタイムスタンプを 5 秒ごとに `/tmp/sl5_aura/aura_engine.heartbeat` に書き込みます (`scripts/py/func/main.py` のメインループ)
- 起動ラッパー`scripts/activate-venv_and_run-server.sh`は、再起動が必要かどうかを決定するためにこのファイルを読みます

## Watchdog スクリプト

- ロケーション: `scripts/monitoring/heartbeat/watchdog_check.sh`
- cron で毎分実行
- 現在の時刻をハートビートタイムスタンプと比較
- ステープルのしきい値:30秒(6x通常の書き込み間隔)
- 状態は、`scripts/monitoring/state/heartbeat_status` (`ok` または `stale`) で追跡され、すべてのストールチェックではなく、ok でのみスナップショットをトリガーします。

## スナップショットコンテンツ

スタイルへの移行では、`scripts/monitoring/snapshot/collect_snapshot.sh`は`incidents/`にタイムスタンプされたファイルを書き込みます。

- プロセスステータス(`pgrep -af`)
- `log/aura_engine.log`の最後の200ライン
- メモリ(`free -h`)とディスク(`df -h`)
- `dmesg` tail (システム設定による権限エラーで失敗します)
- `uptime`

## 回転

`scripts/monitoring/snapshot/rotate_snapshots.sh`は10の最新のスナップショットを保持し、古いものを削除します。

## 境界を調整する

`scripts/monitoring/heartbeat/watchdog_check.sh`で`STALE_THRESHOLD_SECONDS`を編集します。

## 既知の制限

`dmesg`は、一部のシステムで高い権限を必要とする場合があります。 もしそうなら、スナップショットの dmesg セクションでは、カーネルログ出力の代わりに許可エラーを表示します。

## 関連

`docs/TROUBLESHOOTING.md`は、ストール・ハートビートのユーザー・フェース・ステップを持っています。
