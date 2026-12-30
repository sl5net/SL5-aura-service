> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

## 문제: 아우라 중지 반응 / Heartbeat Goes Stale

**일반:** 아우라는 일하고, 그 후에 조용히 멈추었습니다. 충돌 대화 상자 없음, 명백한 오류 없음.

**체크 심박수 연령:**
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
30 위의 값은 심박수는 stale (Aura 가능성이 hung 또는 사망)입니다.

**공정이 여전히 실행되는 경우 확인:**
```bash
pgrep -af aura_engine.py
```

** 자동 사고 스냅 샷 : **

watchdog는 cron을 통해 매 분마다 심박수를 확인합니다. 스테이플이 되면 스냅샷은 `incidents/`(로그 꼬리, 프로세스 상태, 메모리, 디스크, 가동 시간)에 자동으로 저장됩니다.
```bash
ls -la incidents/
```

**시작하지 않은 경우:**
```bash
scripts/restart_venv_and_run-server.sh
```

**Watchdog 소스:** `scripts/monitoring/heartbeat/watchdog_check.sh`


# 문제 해결 SL5 아우라

## 빠른 진단

현재 시작:

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

## 문제: 아우라는 시작하지 않습니다

**일반:** 시작 소리 없음, `pgrep`에서 표시된 과정 없음.

** 로그인 확인:**
```bash
tail -30 log/aura_engine.log
```

**일반 원인:**

| 로그인 오류 | 수정 |
|---|---|
| `ModuleNotFoundError` | 설정 스크립트 다시: `bash setup/manjaro_arch_setup.sh` |
| `No module named 'objgraph'` | `.venv`가 다시 생성되었습니다. - 재설치: `pip install -r scripts/infra/requirements/requirements.txt` |
| `Address already in use` | 오래 된 과정: `pkill -9 -f aura_engine` |
| `Model not found` | 누락된 모델의 재시작 설정 |
| `pygame.mixer not available` | 아래에서 "노동"을 참조하십시오 |

---

## 문제: 시작에 소리 없음 (pygame.mixer)

**일반:** `pygame.mixer`에 대한 경고 또는 오류가 없습니다. Aura 시작
그러나 소리가 없다.

** 원인:** 시스템의 pygame 빌드는 오디오 지원이나 SDL2를 포함하지 않습니다.
오디오 라이브러리가 누락되었습니다.

** Arch/Manjaro에 Fix: **
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

** Ubuntu/Debian에서 Fix:**
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

Aura는 소리없이 계속 작동합니다 - 이것은 치명적인 오류가 아닙니다.

---

## 문제: 첫 번째 토론 후 아우라 충돌

**일반:** 한 번 작동하면 조용히 죽는다.

** 체크인:**
```bash
cat /tmp/aura_stderr.log | tail -30
```

**`Segmentation Fault` 또는 `double free`를 볼 경우: **

이것은 glibc 2.43+를 가진 체계에 알려진 문제점입니다 (CachyOS, 새로운 아치).

```bash
sudo pacman -S mimalloc
```

mimalloc은 start script에 의해 자동으로 사용됩니다. 그것이 활성화되었는지 확인하기 — 당신은 시작에 이것을 볼 수 있어야:
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

## 문제: 방아쇠 열쇠는 아무것도 없습니다

**일반:** 당신은 단축키를 누르지 만 아무것도 일어나지 않습니다 - 소리, 텍스트 없음.

**파일 watcher가 실행중인 경우 체크:**
```bash
pgrep -a type_watcher
```

아무것도 나타나지 않는 경우, Aura를 다시 시작:
```bash
./scripts/restart_venv_and_run-server.sh
```

** 트리거 파일이 생성 된 경우 확인 :**
```bash
ls -la /tmp/sl5_record.trigger
```

파일이 생성되지 않은 경우 단축키가 작동하지 않습니다. — 아래를 참조하십시오.

---

## 문제: Hotkey Wayland에서 작동하지 않음

**Symptom:** CopyQ가 설치되고 구성되었지만 단축키를 눌러
Wayland 세션에 아무것도 없습니다.

** 원인 : ** CopyQ 글로벌 단축키는 Wayland에서 믿을 수 없습니다.
추가 구성. KDE 플라즈마, GNOME 및 기타에 영향을 미치는 영향
웨이랜드 작곡가.

## 선택권 1: KDE 체계 조정 (KDE 플라스마를 위해 추천되는)

1. 오픈 ** 시스템 설정 → 단축키 → 사용자 지정 단축키 **
2. type**Command/URL의 새로운 단축키 만들기**
3. 명령을 설정:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. 선호된 키 조합을 할당하십시오 (예를들면 `F9` 또는 `Ctrl+Alt+Space`)

## 선택권 2: dotool (모든 Wayland compositor에 일)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

그런 다음 데스크탑의 단축 관리자를 사용하여 실행하십시오.
```bash
touch /tmp/sl5_record.trigger
```

## 옵션 3: ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

그런 다음 실행하려면 단축키를 구성하십시오.
```bash
touch /tmp/sl5_record.trigger
```

## 옵션 4 : GNOME (dconf / GNOME 설정 사용)

1. 오픈 **설정 → 키보드 → 사용자 지정 단축키 **
2. 명령으로 새로운 단축키 추가:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. 키 조합 할당

### 선택권 5: Wayland 고침을 가진 CopyQ

일부 Wayland compositors는 CopyQ를 사용하여 작업을 수행 할 수 있습니다.
```bash
QT_QPA_PLATFORM=xcb copyq
```

XWayland를 사용하는 이력 CopyQ는 글로벌 단축키를 지원합니다.

---

## 문제: 텍스트 Appears 하지만 수정 없이

**일반:** Dictation은하지만 모든 것은 더 낮은 케이스, 문법 수정을 유지합니다.

**LanguageTool가 실행중인 경우 확인:**
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

이 오류를 반환하면, LanguageTool는 실행되지 않습니다. Aura가 시작해야
자동으로 — LanguageTool와 관련된 오류에 대한 로그를 확인:

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

**Check LanguageTool 로그:**
```bash
cat log/languagetool_server.log | tail -20
```

---

## 문제: DEV MODE의 아우라 행

**일반:** `DEV_MODE = 1`로, Aura는 첫번째 방아쇠 후에 걸고 멈추십시오
응답.

** 원인:** 다수 실에서 높은 통나무 양은 로깅 시스템을 과부하.

**:** `config/filters/settings_local_log_filter.py`의 로그 필터 추가:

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

파일을 저장 — Aura는 필터를 자동으로 다시로드합니다. 자주 묻는 질문

---

## 문제: 플러그인.zip 끝없는 / 높은 CPU 성장

**Symptom: ** 100% CPU의 가득 차있는 속도에 팬, `plugins.zip`는 멈추지 않고 성장합니다.

** 원인:** 안전한 패커는 무한한 루프에서 파일을 재 포장합니다.

**:** `.blob` 및 `.zip` 파일이 타임스탬프 스캔에서 제외됩니다.
`scripts/py/func/secure_packer_lib.py` 주변 라인 86:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

이 라인이 누락되면 추가하십시오.

---

## 문제: 규칙은 Firing하지 않습니다

**일반:** 당신은 방아쇠 구문을 결정하지만 규칙은 아무것도하지 않습니다.

**체크리스트:**

1. 올바른 파일의 규칙은? (`FUZZY_MAP_pre.py` = 언어 도구 전에,
   `FUZZY_MAP.py` = 이후)
2. 저장된 맵 파일입니까? Aura reloads on save — 로그인 확인
   `Successfully reloaded`.
3. 본은 Vosk가 실제로 transcribes를 어떻게 일치합니까? 자주 묻는 질문
   원료 transcription:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. `only_in_windows` 세트이며 잘못된 창이 활성화됩니까?
5. 가장 일반적인 규칙은 먼저 일치합니까? 규칙은 top-to-bottom을 처리한다.
   일반적인 것의 앞에 특정한 규칙을 두십시오.

---

## Bug Reports에 대한 로그 수집

문제를 보고할 때, 다음을 포함합니다:

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

에 게시: [GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
