> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# 설정/설정.py
# ===============================================================================
# DEFAULT CONFIGURATION - 직접하지 마십시오!
# ===============================================================================
# 이 파일의 변경은 git pull/update에 과잉됩니다.
# 게다가, config/settings local.py가 존재하는 경우, 여기에 편집은 EFFECT가 없습니다.
#
# CONFIGURE에 대한 방법 :
config/settings local.py 예제.txt를 config/settings local.py로 복사
config/settings local.py 내부의 값을 편집합니다 (Git에 의해 지정)
# ===============================================================================

수입 os

scripts.py.func.determine 현재 사용자 가져오기에서 현재 사용자를 결정


서비스 시작 OPTION = 0
#Option 1 : 인터넷 연결이있을 때에만 서비스를 시작합니다.
# false를 설정, "silent"
#Option 11 : 실험 : 시스템은 오프라인 때 8 초에 재부팅됩니다.


진정한 = True
# ENABLE WAKE WORD = True: 활동 기록 세션 중,

# "Telescope"는 활성 상태와 중단 된 상태 사이의 시스템을 견인한다.
# Auto-start 모형 짐 후에 듣는 것은 (필요한 트리거 열쇠 없음).
WORD 자동 시작 = True
# WORD AUTO START=True를 WAKE 할 때, 중단된 상태로 시작하십시오 (amber pause 아이콘).
WORD START 종료 = True

현재 사용자, = 현재 사용자를 결정합니다()
print(f'hi, hello, 환영: {current user}')
현재 user = user name = USER NAME = str(current user) # fallbacks

# 로컬 개발을위한 특정 생산 검사를 비활성화하는 True로 설정
# e.g., 래퍼 스크립트 시행.
# DEV MODE = 1 # ︎️ LOG ONLY 필터가 필요합니다! docs/dev mode 설정 참조.md
DEV 모드 = 0
DEV MODE 모든 처리 = 0
DEV MODE 쇼 창 제목 재료 = 0
DEV MODE는 개인지도가 발견했을 때 보여줍니다 = 0
DEV MODE 메모리 = 0
DEV MODE zip 처리 = 0

# --- 입력 설정 ---
# X11의 기본은 'xdotool'입니다. Wayland의 기본값은 'dotool'입니다.
# X11에 레이아웃 문제가 있으면 "dotool"로 설정하십시오.
# 시스템 기본값을 사용하려면 주석.
x11 입력 방법 OVERRIDE = "dotool" #intall 예제 : 1 : pamac build dotool, yay -S dotool 2 : sudo gpasswd -a $ 사용자 입력 3 : echo 'KERNEL=="uinput", GROUP="input", MODE="0660", OPTIONS+="static node=uinput"' | sudo tee /etc/udev/rules. d/80-dotool.rules 4: sudo udevadm 제어 --reload-rules && sudo udevadm 트리거 5: reloggin

# x11 입력 방법 OVERRIDE = ''# fallback는 xdotool입니다. e.g. 당신은 dotool를 놓지 않을 경우

# 시험:
# 발판 &
# echo "type hello" | 도툴

soundMute = 1 # 1 정말 좋습니다. 녹음이 종료되면 알 수 있습니다.
사운드UnMute = 1
soundProgram로드 = 1

사용 가능한 자동 언어 수정 = False # Deprecated . 더 나은 false로 설정

# --- 알림 설정 ---
# 새로운 사용자의 기본값은 가장 동위 수준입니다.
통지 레벨 = 1 # 0 = 렌즈, 1 = 독립, 2 = 포도당


기록 오버레이 (OSD)
사용 가능한 = True
OVERLAY TOPMOST = 진정한
"tr" # "tr" 또는 "bl"
OVERLAY IDLE MODE = "숨겨진" # "숨겨진"또는 "뱀"

구멍 크기 = 36
# RECORDING OVERLAY WAKE WORD HINT = "active" # "active", "always", 또는 "off"
OVERLAY WAKE WORD HINT = "always" # "active", "always", 또는 "off"
OVERLAY WAKE WORD TEXT = "텔레스코픽"


STARTUP에 대한 쇼트 = True
오픈 = False

시그니처 코OLDOWN = 50 # 600

# Б️ (symbols 및 아이콘이 나중에 잘라 )
# 때때로 e.g.in twitch: 삭제: Nightbot: @seeh74 -> 죄송합니다, 권한없이 링크가 게시되지 않습니다!
#·ᄂdeAura SL5.de/Aura
#FreedomLadder #FreeSoftware #FSF #SL5Aura SL5.de / 아우라

# 시그니처='БSL5net ܧ Aura'
#signatur='실제 이름입 SL5net Aura니다.
#signatur='БSL5net 아우라'
# signatur=' ᄂ5dedeAAura'
# signatur=' Sᄂ5dedeAAura' # 이 l는 gemini에서 보이지 않는
#signatur='БSL5dedeAAura'
# signatur=' SL5dedeAAura' # 나는이 11.11.'25 09:58 화
#now (원래: '지금', ).
#signatur=',・SL5·deąAura' # 나는이 11.11.'25 09:58 화
서명 = '''
시그니처='БSL5net ܧ Aura'
signatur1=f'{signatur}' # (전원)

비밀번호
    "pt-br": "Tradução de Voz",
    "en": "Voice Translation",
    "ar": "تحديت الترجمة",
    "예":어떤 것"
    "de": "언어 번역",
    "DEFAULT": # 가을
}




# 형식 : { "Regex Patterns": ( "Signature Text", 초안의 Cooldown ) }
표시 = {
    r"0 a\.d\.": ("SL5net >> 아우라", 14401), # 14401 = 4 h + 1 SEC:D autocivp/moddata/autocivP README.txt의 이름
    r"Matrix|Discord": ("БSL5net 🇨🇳 Aura", 3600), # 1 채팅 시간
    r"Outlook|Mail": ("-- Aura --", 86400), 이메일 1 일
    r"\|gmail": (", 86400), 이메일 1일
    r"\.py|console|kate|commander|Google AI Studio|google ai studio|google ai studio": (", 999999),
    r.*": ("Б[ SL5net Aura], 1800) # 30 분 Fallback

}

TRANSLATION ENGINE = "trans" # "trans" (온라인) 또는 "argos" (오프라인)
TRANSLATION SHOW 공구 참고 = True

# --- 업데이트 구성 (DEV MODE = 0) ---
# 옵션:
# "commits" - 분기마다 새로운 커밋을 확인하십시오 (밤 / 개발)
# "releases" - 공식 GitHub 릴리스에서만 확인 (stable)
False - 비활성화 업데이트 체크 (오프라인 기본)
STARTUP = "commits"의 업데이트에 대한 체크

# --- 언어 모형 선적 ---
# Vosk 모델 폴더 이름의 목록은 메모리가 허용하는 경우 시작시 사전 로드합니다.

PRELOAD 모델 = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # e.g. ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
#PRELOAD 모델 = ["vosk-model-de-0.21"]
#PRELOAD 모델 = ["vosk-model-de-tuda-0.6-900k"]

만약 현재 user == 'SL5.de':
    PRELOAD 모델 = ["vosk-model-de-0.21"]


if os.environ.get('CI') == 'true':
    # CI alwais에서는 더 작은 영어 모델을 사용합니다.
    PRELOAD 모델 = ["vosk-model-small-en-us-0.15"]


LOWERCASE WINDOW TITLES = True # False를 설정하여 케이스 감지 창 일치


# 설정/설정.py

# ============================================================
Text-to-Speech (TTS) 구성
# ============================================================
# TTS 서브 시스템의 마스터 토글 (0 = 비활성화, 1 = 활성화)
PLUGIN HELPER TTS 케이블 = 1

# PRIMARY ENGINE SELECTION: 'Piper' 또는 'espeak'
PRIMARY SPEAK 사용 = 'Piper'

# --- 파이프 서버 연결 (선택 사항 : PRIMARY SPEAK = 'Piper') 사용시 사용 ---
PIPER SERVER PATH = "~/projects/py/TTS"
파이버 호스버 = "127.0.0.1"
PIPER SERVER 포트 = 5002
PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# Timeout Server-answer (Sec에서) :
파이버 타임 아웃 = 2.0

Secondary Piper 공급자 fallback (Wyoming 프로토콜)

호밍 파이퍼 호스 = "127.0.0.1"
호밍 파이퍼 포트 = 10200

# --- 일반 Fallback ---
# Piper가 (0 = 비활성화, 1 = 활성화)에 도달 할 수없는 경우 Fallback
ESPEAK FALLBACK 사용 = 1
ESPEAK 팬백 AMPLITUDE = 80


오디오 GUIDANCE ENABLED=True

INPUT METHOD="도구"

TRINO 케이블 = False

# Admin Gateway: ADMIN GATEWAY PORT의 경량 FastAPI 서비스.
# 활성화할 때, 항상 유지하고 수요에 Streamlit admin UI를 스팸.
#Allows Cold-start는 수동 시작 없이 브라우저 bookmark를 통해 접근합니다.
ADMIN 게이트웨이 케이블 = True
ADMIN 게이트웨이 포트 = 8830

# 컴퓨터에 저장되는 텍스트 결과는 컴퓨터에서 다른 사용자가 읽을 수 있습니다.
암호화된 캐시를 저장하고 싶습니까? 예를 들어, Linux에서 컴퓨터가 재부팅 된 경우 자동으로 삭제 된 임시 디렉토리를 사용할 수 있습니다 (원래: 'Linux에서, 예를 들어, 컴퓨터 재시작시 자동으로 삭제되는 임시 디렉토리를 사용할 수 있습니다).

# 암호화된 폴더 구성/맵/ yourdata를 입력하면 암호화된 데이터를 보관할 수 있으며, 암호화된 zip으로 암호화된 후, 개방된 복사본이 없습니다.
# 이 폴더는 사용하기 전에 자동으로 해제됩니다 (원래: '이 폴더는 자동으로 해제됩니다'). 당신이 그들을 원하지 않는 경우, 당신은 스스로 삭제해야합니다.
경로를 암호화 현금 = 'data'




# --- LanguageTool 서버 ----
# 기존 LT 서버를 사용하는 True로 설정한다. 당신의 위험에!
# 응용 프로그램은 자체 서버를 시작하지 않고 외부를 중지하지 않습니다.
사용 EXTERNAL 언어 도구 = False # 기본값 : False

위의 옵션이 True 인 경우 외부 서버의 URL.
일반 언어 도구 URL = "http://127.0.0.1:8081"

# 설정/설정.py
# 내부 서버 설정 (사용한 경우)


# --- 텍스트 수정 설정 ---
# LanguageTool 규칙의 범주가 활성화 된이 사전 제어.
# 이 응용 프로그램은 이러한 설정을 사용하여 활성화 / 비활성화 규칙 범주
# 텍스트를 검사 할 때. 카테고리를 false로 설정하여 제안을 무시합니다.

# 사실이 모든 규칙을 호출하면
기본 모드는 모두 = True

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
비율 논리의 설명
비율 = 원본 텍스트 길이 / 변경을했다 : 많은 문자 (평균)가 하나의 변경에 대응하는 방법을 계산합니다.

비율 < lt 건너뛰기 비율 임계값: 비율이 낮은 경우 (안전 임계값보다는), 우리는 LanguageTool를 건너.
"""

PLUGINS ENABLED = 참

PLUGINS DISABLED = 참



엠에디터 플러그 인 참조:Blocker
    "표준 행동 / 표 확성": 거짓,
    "표준 작업/wikipedia 지역": 팔,
    "game": 사실,
    "empty all": 거짓,
    1 수집 일치하는 훈련: 진실,
}

# 옵션 글로벌 규칙 / 플러그인 포함 (wildcards, 're:...', '!' override, '@timeout:Ns', '@event:...')
RULES EXCLUDE = []


₢ 킹



# 재시작. python 부분에서 구현:
명상 = ". "
# SENCTENCE = ""을 설정하면 원할 때.

FILE4REPLACEMENT 사용 = True
FILE4REPLACEMENT ALLOW PATH 여행 = False
FILE4REPLACEMENT ALLOWED PREFIXES = ('-', '.') # 빈 목록/None = 어떤 비 알파 주요한 차든지 허용하십시오. 기본값은 ('-', '.')
파일4REPLACEMENT DENY PREFIXES =
    "/등",
    "/proc",
    "/dev",
    "/var/lib",
    "/뿌리",
    "C: 윈도우"
    "C:\Program Files",
)

SPACES BETWEEN 숫자 = 0
# 또는 하단의 규칙을 확인: # config/maps/plugins/numbers to digits/en-DE/FUZZY MAP pre.py

# 녹음 및 권한
지속 시간 WINDOW = 90
설날 = 3


# 과태는 체계 DEFAULT, 정수로 놓일 수 있습니다 (장치 색인)
# 또는 문자열

STT 엔진을 위한 오디오 입력 소스를 선택하십시오:
# ------------------------------------------------
# 없음:
# 표준 모드. 시스템의 기본 입력 장치(예: 헤드셋)를 사용합니다.
#
# 'UNIFIED AUDIO INPUT':
# 고급 Linux 전용 모드. 마이크와 데스크탑 모두 캡처
# 오디오 (Aura, 시스템, 라디오, TV ... 소리의 사용) 동시에.
# 가상 "Unified Sink"를 만들고 routing을 자동으로 관리합니다.
# 'pactl'을 통해 (PulseAudio/PipeWire).
리눅스에서, 이것은 일시적으로 오디오 소스를 다리.

사전 등록 시간 = 12
# SPEECH 일시 중지 = 0.6


# INITIAL WAIT TIMEOUT = 초기 침묵 시간
# SPEECH PAUSE TIMEOUT = 2.0 # 기본
SPEECH 일시 중지 = 1
# SPEECH 일시 중지 = 999999
# 과태 값: 2


오디오 입력 DEVICE = 'SYSTEM DEFAULT'
# AUDIO 입력 DEVICE = 'MIC 및 DESKTOP'
# 사전 등록 시간 = 12
# SPEECH 일시 중지 = 5

# 영구 녹음을 원한다면 설정할 수 있습니다.
# 표준 모드를 위한 안전 한계 (둘째로) (ENABLE WAKE WORD=True).
최대 연결 시간 = 60.0

# (둘째로) 웨이브 / 퍼스트 모드 (6h); 0 또는 아무도 비활성화.
WAKE WORD MAX RECORDING TIMEOUT = 최대 연결 시간 * 60 * 6



# SPEECH 일시 중지
# 확실히 Aura를 가속화 레버:
# 응답 시간 (키 레버) : 설정 local.py에서 더 낮은 SPEECH PAUSE TIMEOUT
# (예 : 0.5 또는 0.8). Aura는 문장 후 더 빨리 처리 시작, 감각
# 즉시 “Snappy”.



샘플 비율 = 16000

# 시스템
CRITICAL THRESHOLD MB = 1024년 * 2

텔레콤 = 8082

# 8081은 Eloquent에 의해 LG에 사용됩니다. 전에 그것은 8082이었다

LanguageTool 서버 구성
언어 도구 기본 URL = f"http://127.0.0.1:{LANGUAGETOOL PORT}"
언어 도구 URL = f"{LANGUAGETOOL BASE URL}/v2/check
언어 도구 라이브 PATH = "LanguageTool-6.6/languagetool-server.jar"

Scratchpad 검토 모드 (통합적인 보정을 가진 Eloquent-style 완충기)
# 실험 (s, 11.9.'26 21:34 금)


# AURA SELF TEST RUNNING 또는 CLI/test 출력 dir override (DEV MODE와 함께 작동 = 1)
# FUZZY MAP 사전 바이패스 스크래치패드의 풀 매치 규칙 및 직접 주사 (예를 들어, 명령 / 형식).
# Normal dictation, FUZZY MAP 규칙 및 Scratchpad에 비 풀 매치 텍스트 경로.
# 출력 dir override를 가진 CLI/API 요청은 항상 Scratchpad를 우회합니다.
SCRATCHPAD 리뷰 모드 케이블 = True
# SCRATCHPAD 리뷰 모드 케이블 = False

# Scratchpad의 초기 언어 도구 모드 : "sync" | "async" | "skip"
SCRATCHPAD INITIAL LT MODE = "동화"


NOTIFY 종료 PATH = "/usr/bin/notify-send"
XDOTOOL PATH = "/usr/bin/xdotool"

TRIGGER 파일 PATH = "/tmp/sl5 record.trigger"

자동 감지 Java 경로
# JAVA EXECUTABLE PATH = r"/usr/bin/java"

#는 재시작하지 않습니다. sh 부분에서 구현. TODO는 창을 위해 실행합니다:
# 사용. 모든 Windows 용. 다른 예:
# 자동차 종료 REGEX APPS = "."
자동 엔터 AFTER DICTATION REGEX APPS = "(ExampleAplicationThatNotExist)"
Windows용 TODO 구현


자동 감지 Java 경로
JAVA EXECUTABLE PATH = r"/usr/bin/java"

LOG 시작시 삭제 = True
자기 테스트에서 로그 = False

# 방아쇠 변형 모드 : "aura and auri" | "auri only"
AURA VARIANT MODE = "아우라와 아우리"

