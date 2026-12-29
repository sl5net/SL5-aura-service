> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# config/settings.py ディレクティブ
# ===============================================================================
# 決定的な構成 — 拒否しないでください!
# ===============================================================================
# このファイルの変更は、git pull/update に上書きされます。
# さらに、config/settings local.py が存在している場合は、ここで編集すると、EFFECT はありません。
#
# 具体的な方法:
config/settings local.py の example.txt をコピーして local.py の設定/設定を行います。
config/settings 内の値を local.py で編集 (Git で無視)
# ===============================================================================

輸入のos

scripts.py.func.determine の現在のユーザのインポートから現在のユーザが現在のユーザを識別する


サービス開始オプション = 0
#Option 1: インターネット接続があるときにのみサービスを開始します。
# "silent" で false を設定
#Option 11: 実験的: オフラインで8秒でシステムが再起動します。


注目のWake WORD=真
# ENABLE WAKE WORD = True: アクティブな録音セッション中に、

# "Telescope" は、アクティブとサスペンド状態の間のシステムをトグルすると言っています。
# モデルの負荷(トリガーキーは必要ありません)の後に自動起動のウェイクワードリスニング。
WAKE WORD AUTO START=真
# WAKE WORD AUTO START=True の場合、中断された状態(アンバー一時停止アイコン)で起動します。
ワークワードスタートサスペンデッド = True

現在のユーザ、 = 現在のユーザ() を
print(f'hi、hello、歓迎:{current user}')
現在のユーザ = ユーザ名 = USER NAME = str(現在のユーザ) # フォールバック

# ローカル開発のための特定の生産チェックを無効にするために真に設定
#例えば、ラッパースクリプトの執行。
# DEV MODE = 1 # ︎️ LOGのみフィルターが必要です! docs/dev モードの setup.md を参照してください。
DEVモード = 0
DEV MODE すべての処理 = 0
DEV MODE ショーウィンドウのタイトルの要素 = 0
プライベートマップが見つかった場合 DEV MODE ショー = 0
DEV MODEメモリ = 0
DEV MODE zip 処理 = 0

# --- 入力設定---
# X11 のデフォルトは 'xdotool' です。 Waylandのデフォルトは'dotool'です。
# X11 にレイアウトの問題がある場合は、これを "dotool" に設定します。
# システムデフォルトを使用するためにそれをコメントします。
x11 入力方法 OVERRIDE = "dotool" #intall の例: 1: pamac build dotool , yay -S dotool 2: sudo gpasswd -a $ USER 入力 3: echo 'KERNEL=="uinput", グループ="input", MODE="0660", OPTIONS+static node=uinput"   sudo tee /etc/udev/rules. d/80-dotool.rules 4: sudo udevadm コントロール --reload-rules && sudo udevadm トリガー 5:log regin

# x11 入力方法 OVERRIDE = ''# フォールバックは xdotool です。 例えば dotool が設定されていないとき

# テスト:
# ドトール&
# echo "type hello" | ドツール

SoundMute = 1 # 1 は本当にお勧めします。 録画が終了した時を知る
サウンドアンミュート = 1
サウンドプログラムロード = 1

ENABLE AUTO LANGUAGE DETECTION = 偽 # 廃止 設定を false にする

# --- 通知設定 ---
# 新規ユーザのデフォルトは最も動詞レベルです。
認証レベル = 1 # 0=Silent, 1=Esential, 2=Verbose


録音オーバーレイ(OSD)
RECORDING OVERLAY ENABLED = 真
RECORDING OVERLAY TOPMOST = 真
RECORDING OVERLAY POSITION = "tr" # "tr" または "bl"
レコードオーバーレイ IDLE MODE = "hidden" # "hidden" または "pentagon"

レコードオーバーレイサイズ = 36
# RECORDING OVERLAY WAKE WORD HINT = "アクティブ" # "アクティブ"、"常に"、"オフ"
RECORDING OVERLAY WAKE WORD HINT = "always" # "active", "always", "off"
RECORDING OVERLAY WAKE WORD TEXT=「テレスコープ」


STARTUPで見る
開いたまま歩く=偽物

シグネチャークールダウン = 50 # 600

# Б️ レコード (symbols と icons は 後で カット )
# 時々 e.g.in twitch: 削除: ナイトボット: @seeh74 → 申し訳ありません、このコンテンツはただ今 アメリカ英語 のみです。
#・ടᄂ⠄de╱Aura SL5.de/Aura
signature=' #FreedomLadder #FreeSoftware #FSF #SL5Aura SL5.de/Aura

# signature='БSL5net は Aura'
#signatur='ι[] SL5net オーラ
#signatur='БSL5net オーラ'
# signatur=' ടᄂ55de╱Aura'
# signatur= ' S۪۫۰۰۪۫5⠄de╱Aura' # この l は gemini で見えない
#signatur='БSL5⠄de 'Aura' さん
# signatur=' SL5╱de╱Aura' # この11.11.'25 09:58 火
#now (オリジナル: 'now', ).
#signatur=',·SL5·de·Aura' # 私はこの11.11.'25 09:58 火曜日が好き
シグネチャ=''
signature='БSL5net は Aura'
signatur1=f'{signatur}' # (パワード by

語学レッスン
    "pt-br": "Tradução de Voz",
    "en": "Voice Translation"、"
    "ar": " ت ت ا ا ة ة ة ة ة ة
    "Yes": 言葉の翻訳"
    "de": "言語翻訳",
    "DEFAULT": #フォールバック
}




# フォーマット: { "Regex Patterns": "Signature Text"、Cooldown in Seconds"
SIGNATURE MAPPING(シグネチャーマッピング)
    r"0 a\.d\": ("SL5net >> Aura", 14401) # 14401 = 4 h + 1秒 :D autocivp/moddata/autocivP IconNames README.txt の名称
    r"Matrix|Discord":("БSL5net ◀Aura", 3600), # 1 時間のチャット
    r「Outlook|メール」:(「---- Aura --」、86400経由の送信)、メール1日
    r"\|gmail":(", 86400)、# 1 日はメール
    r"\.py|コンソール|カテ|コマーダー|Google AI Studio|google ai studio|google ai studio|google ai studio|【公式】
    r.*":("Б[ SL5net Aura"、1800) # 30 分フォールバック

}

トランスレーションエンジン = "trans" # "trans" (online) または "argos" (offline)
トランスレーションショーツールノート = 真実

# --- 更新構成(DEV MODE = 0の場合)---
# オプション:
# "commits" - ブランチ上のすべての新しいコミットをチェックする(毎晩/開発)
# "releases" - GitHub 公式リリース(stable)のみをチェック
偽 - 無効な更新チェック (オフラインデフォルト)
スタートアップのアップデートをチェックする = "コミット"

# --- 言語モデル プレロード---
# メモリが許せば、起動時にプリロードするVoskモデルフォルダ名のリスト。

プリロードモデル = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # e.g. ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
#PRELOAD MODELS = ["vosk-model-de-0.21"]
#PRELOAD MODELS = ["vosk-model-de-tuda-0.6-900k"]

現在のユーザ == 'SL5.de' の場合:
    プリロードモデル = ["vosk-model-de-0.21"]


os.environ.get('CI') == 'true' の場合:
    # CI alwais では、より小さい英語モデルを使用します。
    プリロードモデル = [「胸モデル-小型-en-us-0.15」]


LOWERCASE WINDOW TITLES = True # ケースに敏感なウィンドウマッチングを有効にするためにFalseに設定


# config/settings.py ディレクティブ

# ============================================================
テキストツースピーチ(TTS)構成
# ============================================================
# TTSサブシステム用のマスタートグル (0 = 無効, 1 = 有効)
プラグインヘルパー TTS エンABLED = 1

# PRIMARY ENGINE セレクション: 'Piper' または 'espeak'
PRIMARY SPEAK = 'Piper'として使用

# --- パイパー サーバー接続(オプション: PRIMARY SPEAK = 'Piper' として使用した場合に使用されます) ---
PIPER SERVER PATH = "~/プロジェクト/py/TTS"
PIPER SERVER HOST = "127.0.0.1"
PIPER SERVERポート = 5002
PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# Timeout Server-answer (Sec で):
PIPER SERVERタイムアウト = 2.0

二次パイパープロバイダーフォールバック(Wyomingプロトコル)

ピンパーホスト = "127.0.0.1"
ワイミングパイプポート = 10200

# --- 一般的なフォールバック ---
# Piperが到達できないとエスピークへのフォールバック(0 =無効、1 =有効)
ESPEAK FALLBACKを使用する = 1
ESPEAK フォールバック AMPLITUDE = 80


オーディオ GUIDANCE ENABLED=True

INPUT METHOD="ドツール"

TRINO ENABLED = 偽物

# アドミンゲートウェイ: ADMIN GATEWAY PORT の軽量な FastAPI サービス。
# 有効にすると、常にオンにとどまり、Streamlit 管理 UI をオンデマンドで起動します。
手動起動なしでブラウザブックマークを介してコールドスタートアクセスを許可します。
ADMIN GATEWAY エンタブルド=真
アドミンゲートウェイポート = 8830

# コンピューターに保存されているテキスト結果は、コンピューター上の他のユーザーから読み込むことができます。
暗号化されていないキャッシュを保存する場所? たとえば、Linux では、コンピューターが再起動したときに自動的に削除される一時ディレクトリーを使用できます。(例えば、コンピューターが再起動したときに自動的に削除される一時ディレクトリーを使用できます。)

# 暗号化されたフォルダー config/maps/ yourdata を置くと、暗号化された zip でのみ暗号化され、そこにはオープンコピーにすぎない場合、暗号化されたデータを保存することができます。
# このフォルダは、使用前に自動的に解凍されます(元の:'このフォルダは自動的に解凍されます')。 しばらくの間それらを望まない場合は、自分でそれらを削除する必要があります。
暗号化されていないキャッシュをパス = 'data'




# --- 言語ツール サーバー----
# 既存の LT サーバーを使用するには True に設定します。 自分の責任で!
# アプリケーションは、独自のサーバーを起動せず、外部のサーバーを停止しません。
EXTERNAL LANGUAGETOOL = 偽 # デフォルト: 偽

上記のオプションが True の場合、外部サーバーの URL です。
外部LANGUAGETOOL URL = "http://127.0.0.1:8081"

# config/settings.py ディレクティブ
# 内部サーバーの設定(使用した場合)


# --- テキスト修正設定 ---
# 言語ツール規則のカテゴリが有効になっているこれらの辞書制御。
# このアプリケーションは、これらの設定を使用して、有効/無効なルールのカテゴリを使用します
# テキストをチェックするとき。 提案を無視するためにカテゴリを false に設定します。

# 真の呼び出しが反復的にすべての規則を呼び出した場合
デフォルトモードはすべて = True

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
比率論理の説明
比率 = 元のテキストの長さ / 変更を行いました: 1つの変更に対応する文字数(平均)を計算します。

比率 < lt のスキップの比率のしきい値の場合: 比率が低い場合(安全なしきい値よりも)、ランゲージツールをスキップします。
"""

PLUGINS ENABLED = True を表示

PLUGINS DISABLED = True を表示



プラグインエンABLED = {
    "標準アクション/カウント大声":偽、
    "標準アクション/wikipedia local": 偽物,
    「ゲーム」:真、
    "empty all": 偽,
    1は比類のない訓練を集めます:本当、
}

# オプションのグローバルルール/プラグインの除外 (ワイルドカード, 're:...', '!' はオーバーライドを許可します, '@timeout:Ns', '@event:...')
ルールEXCLUDE = []


# カウント ラウド



# 再起動が必要です。 python 部分で実装:
SENCTENCE = "。 "
# SENCTENCE = "" に設定します。

FILE4REPLACEMENT 使用 = 真実
FILE4REPLACEMENT ALLOW PATH TRAVERSAL = 偽物
FILE4REPLACEMENT ALLOWED PREFIXES = ('-', '.') # 空のリスト/なし = 任意の非アルファの主要な文字を許可します。 デフォルトは ('-', '.')
FILE4REPLACEMENT DENY PREFIXES(フューザー)=
    "/etc" は、
    "/proc",
    "/dev" は、
    "/var/lib" は、
    「/root」,
    「C:Windows」
    「C:\\プログラムファイル」
)

リムーブ・スペース NUMBERS = 0
# または下にあるルールをチェック: # config/maps/plugins/numbers から digits/en-DE/FUZZY MAP pre.py

# レコーディング&トランスクリプション
SUPICIOUS TIME WINDOW = 90 インチ
SUPICIOUS THRESHOLD = 3 枚


# デフォルトはシステムDEFAULTで、整数(デバイスインデックス)に設定できます。
# または文字列

STTエンジンのオーディオ入力ソースを選択します。
# ------------------------------------------------
# なし:
# 標準モード。 システムのデフォルト入力デバイス(例、ヘッドセット)を使用します。
#
# 'UnIFIED オーディオ入力':
# 高度なLinux専用モード。 マイクとデスクトップの両方をキャプチャ
# オーディオ(オーラ、システム、ラジオ、TV...音の外部使用)同時に。
# 仮想「統一シンク」を作成し、自動的にルーティングを管理
# 'pactl' で (PulseAudio/PipeWire).
Linux では、オーディオ ソースを一時的にブリッジします。

プレレコードタイムアウト = 12
# ピーチパスタイムアウト = 0.6


# INITIAL WAIT TIMEOUT = 最初のサイレンスタイムアウト
# ピーチパスタイムアウト = 2.0 # デフォルト
ピーチパスタイムアウト = 1
# ピーチパスタイムアウト = 999999
# デフォルト値: 2


オーディオ入力デバイス = 'SYSTEM DEFAULT'
# オーディオ入力デバイス = 'MIC AND DESKTOP'
# プレレコードタイムアウト = 12
# ピーチパスタイムアウト = 5

永続録画が必要な場合は、
# 標準モード(ENABLE WAKE WORD=True)の安全性制限(秒)。
マックスレコードタイムアウト = 60.0

# ウェイクワード/パージスタントモード(6h); 0 または None が無効にするためのハードリミット(秒)。
WAKE WORD MAX RECORDING TIMEOUT = MAX レコードタイムアウト * 60 * 6



# ピーチパスタイムアウト
# 注意してAuraをスピードアップするレバー:
# 応答時間(キーレバー): 設定 local.py で SPEECH PAUSE TIMEOUT を下げる
#(例:0.5または0.8) Auraは、文の後に早く処理し始めます, 感じ
# すぐに「スナッピー」。



サンプルレート = 16000

# システム
CRITICAL THRESHOLD MB = 1024 * 2

LANGUAGETOOL PORT=8082 ポート

# 8081 は、例えば Eloquent によって LG に使用されます。 前の8082

LanguageToolサーバーの設定
LANGUAGETOOL BASE URL = f "http://127.0.0.1:{LANGUAGETOOL PORT}"
LANGUAGETOOL CHECK URL = f"{LANGUAGETOOL BASE URL}/v2/check(チェック)
LANGUAGETOOL RELATIVE PATH = "言語ツール-6.6/languagetool-server.jar"

Scratchpad レビュー モード(インタラクティブな補正によるEloquentスタイルのバッファ)
# 実験 (s, 11.9.'26 21:34 金曜日)


# AURA SELF TEST RUNNING または CLI/test の出力 dir オーバーライド中にバイパス (DEV MODE で動作します = 1)
# FUZZY MAPの事前のフルマッチルールは、スクラッチパッドを迂回し、直接注入します(例:コマンド/フォーム)。
# 通常の dictation、FUZZY MAP ルール、スクラッチパッドへの非完全なテキスト ルート。
#CLI/API は、Scratchpad を常にオーバーライドする出力ディバイドで要求します。
SCRATCHPADレビューモードを有効にする = True
# SCRATCHPADレビューモード = 偽

# Scratchpadの初期言語ツールモード: "sync" | "async" | "skip"
SCRATCHPADの理性的なLT MODE = "非同期"


NOTIFY SEND PATH = "/usr/bin/notify-send"
XDOTOOL PATH = "/usr/bin/xdotool"

TRIGGER FILE PATH = "/tmp/sl5 record.trigger"

自動検出されたJavaパス
# JAVA EXECUTABLE PATH = r"/usr/bin/java"

# 再起動する必要はありません。 sh 部分で実装。 TODO は、Windows 用の実装を行います。
# 使用。すべてのWindows用。 その他の例:
# オートエンターAFTER DICTATION REGEX APPs = ""
オートエンター・アフター・ディクテーション・レグックス・アプリ = "(例:AplicationThatNotExist)"
# TODO はウィンドウの実装


自動検出されたJavaパス
JAVA EXECUTABLE PATH = r "/usr/bin/java" を変換

LOG スタートアップで削除 = True
セルフテストのLOG = 偽

# トリガー変種モード:「aura and auri」 | 「auri only」
AURA VARIANT MODE = "オーラとオーリ"

