> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

## 問題: Aura 応答停止/ハートビート ゴール スタレ

**症状:** Auraが働いていたら、静かに止まった。 クラッシュ ダイアログ、明らかなエラーはありません。

**ハートビート年齢:**
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
30を超える値は、ハートビートがストール(空腹または死亡)を意味します。

**プロセスがまだ実行されているかどうかを確認してください:**
```bash
pgrep -af aura_engine.py
```

**自動インシデントスナップショット:**

watchdog は cron 経由で毎分ハートビートをチェックします。 ストールをすると、スナップショットは`incidents/`(ログテール、プロセスステータス、メモリ、ディスク、稼働時間)に自動的に保存され、最後の10インシデントを保持します。
```bash
ls -la incidents/
```

**実行されていない場合の再起動:**
```bash
scripts/restart_venv_and_run-server.sh
```

**Watchdog ソース:** `scripts/monitoring/heartbeat/watchdog_check.sh`


# SL5オーラのトラブルシューティング

## 速い診断

常にここから始めて下さい:

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

## 問題: Aura は起動しません

**症状:** `pgrep` では起動音、プロセスが表示されない

**ログを確認する:**
```bash
tail -30 log/aura_engine.log
```

**共通原因:**

| ログのエラー | 修正 |
|---|---|
| `ModuleNotFoundError` | セットアップスクリプトを再び実行 | `bash setup/manjaro_arch_setup.sh` |
| `No module named 'objgraph'` | `.venv` 再構築 — `pip install -r scripts/infra/requirements/requirements.txt` |
| `Address already in use` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `Address already in use` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | XINLINECODEX | `Address already in use` | `Address already in use` | `Address already in use` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | `pkill -9 -f aura_engine` | XINLINECODEX | XINLINECODEX | XINLINECODEX | `Address already in use` | XX | XX | XX | XINLINEX | XINLINECODEX | XINLINEX | XINLINEX | XX | XINLINECODEX | XINLINECODEX | XINLINECODEX | XX | XINLINECODEX | XINLINEX | XX | XX | XX | XINLINECODEX | XINLINEX | XINLINEX | X
| `Model not found` | 不足しているモデルをダウンロードするための再実行設定 |
| `pygame.mixer not available` | 下記の「スタートアップの音」をご覧ください |

---

## 問題: スタートアップ(pygame.mixer)でサウンドなし

**症状:** `pygame.mixer`についての警告またはエラーは使用できません。 Auraがスタート
しかし、音を再生しません。

**原因:** システムのpygameビルドには音声サポートやSDL2が含まれていません。
オーディオライブラリは欠落しています。

**アーチ/マンジャロのFix:**
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

**Ubuntu/DebianのFix:**
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

Auraはこれからも音を使わずに働き続けます。これは致命的なエラーではありません。

---

## 問題:最初のディシテーション後のオーラクラッシュ

**症状:** 一度は、静かに死にます。

**チェックスターダー:**
```bash
cat /tmp/aura_stderr.log | tail -30
```

**`Segmentation Fault`か`double free`を見れば:**

これは glibc 2.43+ のシステムに関する既知の問題です (CachyOS、新しいアーチ)。

```bash
sudo pacman -S mimalloc
```

mimalloc は、インストール時に起動スクリプトによって自動的に使用されます。 有効であることを確認 — 起動時にこれを参照してください。
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

## 問題:トリガーキーは何もしない

**症状:** ホットキーを押しながら、何も起こらない - 音、テキストなし。

**ファイルウォッチャーが実行されているかどうかを確認してください:**
```bash
pgrep -a type_watcher
```

何も表示されない場合は、Aura を再起動します。
```bash
./scripts/restart_venv_and_run-server.sh
```

**トリガーファイルが作成されているかどうかを確認してください:**
```bash
ls -la /tmp/sl5_record.trigger
```

ファイルが作成されていない場合は、ホットキーが機能していないので、以下を参照してください。

---

## 問題: ウェイランドで動作しないホットキー

**Symptom:** CopyQをインストールして設定しますが、ホットキーを押します
ウェイランドのセッションでは何もありません。

**原因:** CopyQグローバルホットキーは、Waylandで確実に動作しません
追加設定。 これは、KDEプラズマ、GNOME、およびその他の影響
ウェイランドコンポジタ。

##オプション1:KDEシステム設定(KDEプラズマに推奨)

1. 開いた**システム設定→ショートカット→カスタムショートカット**
2. 型の新しいショートカットを作成する**Command/URL**
3. コマンドを以下のように設定します。
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. お好みのキーの組み合わせ(`F9`や`Ctrl+Alt+Space`など)を割り当てます。

##Option 2: dotool (任意のウェイランドコンポジタ上の作業)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

次に、デスクトップのショートカットマネージャーを使用して実行します。
```bash
touch /tmp/sl5_record.trigger
```

##オプション3:ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

次に、ショートカットを設定して実行します。
```bash
touch /tmp/sl5_record.trigger
```

## Option 4: GNOME (dconf / GNOME 設定を使用して)

1. オープン **設定 → キーボード → カスタムショートカット**
2. コマンドで新しいショートカットを追加します。
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. キーの組み合わせを割り当てる

##Option 5:Waylandの修正と CopyQ

いくつかのウェイランドコンポジショナーは、CopyQ を次のコマンドで起動させることを可能にします。
```bash
QT_QPA_PLATFORM=xcb copyq
```

グローバルなホットキーをサポートする XWayland を使用するには、CopyQ を強制します。

---

## 問題: テキストは、修正なしで表示されます

**症状:** Dictation は機能しますが、すべてのものは小文字、文法の修正はありません。

**ランゲージツールが実行されているかどうかを確認してください:**
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

エラーを返すと、LanguageTool は実行されません。 Auraはそれを始めるべきです
自動的に — LanguageTool に関連するエラーのログを確認します。

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

**チェック言語ツールログ:**
```bash
cat log/languagetool_server.log | tail -20
```

---

## 問題:AuraはDEV MODEでハングします

**症状:** `DEV_MODE = 1` では、Aura は最初のトリガーの後、停止します
お問い合わせ

**原因:** 複数のスレッドからの高ログボリュームは、ロギングシステムを過負荷します。

**修正:** `config/filters/settings_local_log_filter.py` にログフィルタを追加する:

```python
LOG_ONLY = [
    r"Successfully",
    r"CRITICAL",
    r"📢📢📢 #",
    r"window_title",
    r":st:",
]
LOG_EXCLUDE = []
```

ファイルを保存 — Aura はフィルタを自動的にリロードします。 再起動は必要ありません。

---

## 問題: プラグイン.zip 無限 / 高CPUを成長

**Symptom:** 100% CPU、フルスピードでファン、`plugins.zip`は停止することなく成長します。

**原因:** 安全なパケットは、無限ループにファイルを再梱包します。

**修正:** `.blob`と`.zip`ファイルがタイムスタンプスキャンから除外されていることを確認してください。
ライン86の`scripts/py/func/secure_packer_lib.py`を点検して下さい:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

この行が見つからない場合は、その行を追加します。

---

## 問題の規則: 燃えない

**症状:** トリガーフレーズを指示しますが、ルールは何もしません。

**チェックリスト:**

1. 正しいファイルにルールはありますか? (`FUZZY_MAP_pre.py` = 言語ツールの前に)
   `FUZZY_MAP.py` = 後)
2. 地図ファイルは保存されますか? 保存のAuraリロード — ログのチェック
   `Successfully reloaded`.
3. パターンは、Vocsk が実際にトランジストするものにマッチしますか? ログを確認する
   生の転写:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. `only_in_windows` が設定されて、間違ったウィンドウがアクティブですか?
5. 一般的なルールは最初ですか? ルールは、トップ・ツー・ボトムの処理です。
   一般的なものの前に特定の規則を置く。

---

#バグレポートのログ収集

問題の報告には、以下が含まれます。

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

投稿先: [GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
