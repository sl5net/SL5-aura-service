> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Local_LLM_Integration.md).*

#   SL5 Aura 하이브리드 모드 : 로컬 LLM 및 클립 보드 통합

** 서버:** 제품 정보
** 기술:** Ollama (Llama 3.2) + 파일 브리지 아키텍처
**Privacy:** 100% 오프라인

## 개념: "Architect & Intern"

전통적으로, Aura는 결정적인 규칙 (RegEx)에 의존합니다 – 빠르고 정확합니다. 이것은 ** "Architect"**입니다.
**Local LLM 플러그인**는 **"Intern"**로 동작합니다. 그것은 fuzzy 요청을 처리, 텍스트를 요약, 그리고 일반적인 질문에 답변.

##  건축술: 클립보드 교량

Linux (Wayland/X11)의 보안 제한으로 인해 배경 프로세스 (Aura와 같은)는 클립 보드에 직접 액세스 할 수 없습니다. **Bridge Architecture**:

1.  ** 공급자 (사용자 세션):** 작은 쉘 스크립트 (`clipboard_bridge.sh`)는 사용자의 세션에서 실행합니다. 클립 보드를보고 임시 파일 (`/tmp/aura_clipboard.txt`)에 콘텐츠를 미러링합니다.
2.  ** 소비자 (아우라) : ** Python 플러그인이 파일을 읽습니다. 파일 액세스는 범용이기 때문에, 권한 문제는 우회됩니다.

---

## ♨ 설정 가이드

##1. Ollama 설치
```bash
sudo pacman -S ollama xclip wl-clipboard
sudo systemctl enable --now ollama
ollama run llama3.2
```

##2. 브리지 스크립트 설정
`~/clipboard_bridge.sh`를 생성하고 실행할 수 있습니다:

```bash
#!/bin/bash
# Mirrors clipboard to a file in RAM
FILE="/tmp/aura_clipboard.txt"
while true; do
    if command -v wl-paste &> /dev/null; then
        wl-paste --no-newline > "$FILE" 2>/dev/null
    else
        xclip -selection clipboard -o > "$FILE" 2>/dev/null
    fi
    sleep 1.5
done
```

** 중요 : ** 시스템 Autostart에 이 스크립트를 추가하십시오!

##3. 플러그인 논리 (`ask_ollama.py`)

스크립트는 `config/maps/plugins/z_fallback_llm/de-DE/`에 있습니다.
*   ** 트리거 및 모드 : ** `"Computer"` 기본 모드 (`AURA_NORMAL_PROFILE`). `"Aura"`/`"Auri"` (`AURA_VARIANT_MODE` `config/settings.py`) 및 Aura-domain 키워드 스위치 `AURA_TECH_PROFILE` (`intent_router.py`). 선택 `"slow"` modifiers는 캐시를 우회합니다. `exclude_windows`는 브라우저 / 파일 관리자를 건너 뛸 수 있습니다.
*   **Memory:** 자동 15-minute inactivity timeout과 컨텍스트를 위한 `conversation_history.json`를 유지합니다.
*   **Prompt 기술설계: ** 기존의 클립보드 데이터를 기존 대화 컨텍스트를 통해 홀로그램을 방지합니다.

---

## 사용 예제

1.  ** 텍스트를 요약: **
    *   *Action:* 긴 이메일 또는 웹 사이트 텍스트 복사 (Ctrl + C).
    *   *Voice Command:* "컴퓨터는 클립보드에 텍스트를 요약합니다."

2.  **변환/분석:**
    *   *Action:* 코드를 복사 snippet.
    *   *Voice Command:* "Computer, 클립보드의 코드는 무엇입니까?"

3.  ** 일반 채팅:**
    *   *Voice Command:* "컴퓨터는 프로그래머에 대한 농담을 말해줍니다."

4.  ** 메모리 재설정 : **
    *   *Voice Command:* "컴퓨터, 모든 것을 잊지." (Clears JSON 역사).
    
