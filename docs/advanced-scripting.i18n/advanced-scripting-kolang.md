> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# 고급 규칙 동작 : Python 스크립트 실행

이 문서는 사용자 정의 파이썬 스크립트를 실행하여 간단한 텍스트 교체 규칙의 기능을 확장하는 방법을 설명합니다. 이 강력한 기능은 동적 응답을 만들 수 있습니다, 파일과 상호 작용, 외부 API를 호출하고, 연설 인식 워크플로에서 복잡한 논리를 직접 구현합니다.

## 핵심 개념: `on_match_exec`

텍스트를 대체하는 대신, 이제 패턴 일치시 하나 이상의 파이썬 스크립트를 실행하는 규칙을 말할 수 있습니다. `on_match_exec` 키를 규칙의 옵션 사전에 추가하여 수행됩니다.

서비스의 기본 작업은 일치에 대한 정보를 수신하는 것입니다 :

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

그런 다음 행동을 수행하고 새로운 텍스트로 사용될 최종 문자열을 반환합니다.


### 규칙 구조

스크립트 동작 규칙은 다음과 같습니다:

```python
# In your map file (e.g., config/maps/.../de-DE/my_rules.py)
from pathlib import Path

# It's best practice to define the directory path once at the top
CONFIG_DIR = Path(__file__).parent

FUZZY_MAP_pre = [
    (
        '',  # The replacement string is often , as the script generates the final text.
        r'what time is it', # The regex pattern to match.
        95, # The confidence threshold.
        {
            'command_flags': re.IGNORECASE,
            # The new key: a list of script files to execute.
            'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
        }
    ),
]
```
** 키 포인트:**
- `on_match_exec` 값은 ** 목록**이어야 합니다.
- Scripts는 `CONFIG_DIR / 'script_name.py'`가 경로를 정의하는 것이 좋습니다.

---

## 실행 가능한 스크립트 만들기

여러분의 스크립트를 사용하려면 두 가지 간단한 규칙을 따르십시오.
1.  유효한 Python 파일이어야 합니다 (예: `my_script.py`).
2.  `execute(match_data)`라는 기능을 포함해야합니다.

### `execute(match_data)` 기능

이것은 모든 실행 가능한 스크립트의 표준 항목입니다. 시스템은 규칙이 일치 할 때이 기능을 자동으로 호출합니다.

- **`match_data` (dict) : ** 일치에 대한 모든 상황에 포함 사전.
- **Return Value (str):** 함수 **must** 문자열을 반환합니다. 이 문자열은 새로운 처리 된 텍스트가 될 것입니다.

### `match_data` 사전

이 사전은 주요 응용 프로그램과 스크립트 사이의 교량입니다. 그것은 뒤에 오는 열쇠를 포함합니다:

*   `'original_text'` (str) : 전체 텍스트 문자열 *before * 현재 규칙의 교체가 적용됩니다.
*   `'text_after_replacement'` (str) : 텍스트 *after* 규칙의 기본 교체 문자열이 적용되었지만 *before* 스크립트가 호출되었습니다. ( 교체가 ``, this will be the same as `original text`인 경우).
*   `'regex_match_obj'` (re.Match) : 공식 파이썬 regex 일치 객체. **캡처 그룹**에 접근하기에 매우 강력합니다. `match_obj.group(1)`, `match_obj.group(2)` 등을 사용할 수 있습니다.
*   `'rule_options'` (dict) : 스크립트를 트리거하는 규칙에 대한 완전한 옵션 사전.

---

## 예제

### 예제 1 : 현재 시간 받기 (Dynamic Response)

이 스크립트는 하루의 시간에 따라 개인화 된 인사를 반환합니다.

**1. 규칙(지도 파일에서):**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. 스크립트(`get_current_time.py`):**
```python
from datetime import datetime
import random

def execute(match_data):
    """Returns a friendly, time-aware response."""
    now = datetime.now()
    hour = now.hour
    time_str = now.strftime('%H:%M')

    if hour < 12:
        greeting = "Good morning!"
    elif hour < 18:
        greeting = "Good afternoon!"
    else:
        greeting = "Good evening!"
    
    responses = [
        f"{greeting} It's currently {time_str}.",
        f"Right now, the time is {time_str}. Hope you're having a great day!",
    ]
    return random.choice(responses)
```
**요금:**
> **입력: ** "어떤 시간은 그것입니다"
> **입력:** "좋은 오후! 현재 14:30입니다.

### 예제 2: 간단한 계산기 (Making Capture Groups)

이 스크립트는 regex에서 캡처 그룹을 사용하여 계산을 수행합니다.

**1. 규칙(지도 파일에서):**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. 스크립트(`calculator.py`):**
```python
def execute(match_data):
    """Performs a simple calculation based on regex capture groups."""
    try:
        match_obj = match_data['regex_match_obj']
        
        num1 = int(match_obj.group(1))
        operator = match_obj.group(2).lower()
        num2 = int(match_obj.group(3))

        if operator == "plus":
            result = num1 + num2
        elif operator == "minus":
            result = num1 - num2
        else:
            return "I didn't understand that operator."
            
        return f"The result is {result}."
    except (ValueError, IndexError):
        return "I couldn't understand the numbers in your request."
```
**요금:**
> **입력: ** "55 plus 10"
> ** 출력 : ** "결과는 65입니다."

### 예제 3 : Persistent 쇼핑 목록 (파일 I/O)

이 예제는 사용자의 원본 텍스트를 검사하여 여러 명령 (추가, 표시)을 처리 할 수있는 방법을 보여줍니다. 파일에 쓰기하여 데이터를 persist 할 수 있습니다.

**1. 규칙(지도 파일에서):**
```python
# Rule for adding items
('', r'add (.*) to the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),

# Rule for showing the list
('', r'show the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),
```

**2. 스크립트(`shopping_list.py`):**
```python
from pathlib import Path

LIST_FILE = Path(__file__).parent / "shopping_list.txt"

def execute(match_data):
    """Manages a shopping list stored in a text file."""
    original_text = match_data['original_text'].lower()
    
    # --- Add Item Command ---
    if "add" in original_text:
        item = match_data['regex_match_obj'].group(1).strip()
        with open(LIST_FILE, "a", encoding="utf-8") as f:
            f.write(f"{item}\n")
        return f"Okay, I've added '{item}' to the shopping list."
    
    # --- Show List Command ---
    elif "show" in original_text:
        if not LIST_FILE.exists() or LIST_FILE.stat().st_size == 0:
            return "The shopping list is empty."
        with open(LIST_FILE, "r", encoding="utf-8") as f:
            items = f.read().strip().splitlines()
        
        item_str = ", ".join(items)
        return f"On the list you have: {item_str}."
        
    return "I'm not sure what to do with the shopping list."
```
**요금:**
> **입력 1:** "쇼핑 리스트에 우유 추가"
> **입력 1:** "Okay, 쇼핑 목록에 'milk'을 추가했습니다."
>
> **입력 2 : ** "쇼핑 목록보기"
> **입력 2:** "유유가 있는 목록에서."

---

## 모범 사례

-   **서버당 일:** 단일 작업 (예, `calculator.py` 만 계산)에 초점을 맞춘 스크립트를 유지하십시오.
-   **저장 처리:** 항상 `try...except` 블록에서 스크립트의 논리를 감싸고 전체 응용 프로그램을 충돌에서 방지합니다. `except` 블록에서 사용자 친화적 인 오류 메시지를 반환합니다.
-   **외부 도서관:** `requests` 또는 `wikipedia-api`와 같은 외부 라이브러리를 사용할 수 있지만 Python 환경에서 설치되어야 합니다.
-   **보안:** 이 기능은 Python 코드를 실행할 수 있다는 것을 알고 있습니다. 신뢰할 수있는 소스에서 스크립트 만 사용합니다.
-   **Module Lifecycle & State Persistence: ** `on_match_exec`에 등록 된 스크립트는 `spec.loader.exec_module` (`load_module_from_path`)를 통해로드되므로 모듈 레벨 변수는 트리거를 가로지르지 않습니다. `shopping_list.py` 예제와 `random_reminder_loop` 플러그인에서 보이는 것과 같이 디스크 (예를 들어 `Path(__file__).resolve().parent / "state.json"`의 JSON을 통해)에 대한 인식 상태.

## 재사용 가능한 예: 시간 기반 인사말(`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`는 현재 시간(`0–23`)을 사용하여 `match_data['text_after_replacement']`의 인사말 자리 표시자를 해결하는 언어 독립적인 `on_match_exec` 플러그인입니다. 자리 표시자가 없으면 선택한 인사말을 직접 반환합니다.

-   **`cache`:** 일치할 때마다 동적 인사말이 재평가되도록 `'cache': False`를 설정합니다(`docs/Feature_Spotlight/Result_Caching.md` 참조).
-   **`greeting_placeholder`:** 선택적 문자열, 기본값은 `"{greeting}"`입니다. `str.replace`를 사용하므로 템플릿의 다른 위치에 있는 리터럴 중괄호는 안전합니다. Python `f` 문자열 내에서 `{{greeting}}`로 이스케이프합니다.
-   **`greeting_slots`:** `(start_hour, end_hour, candidates)` 항목의 선택적 튜플/목록입니다. 자정 순환(예: `(22, 5, ...)`)이 지원됩니다. `candidates`는 단일 문자열이거나 일련의 변형일 수 있습니다(무작위로 선택됨).

```python
# ---
(r"""
{greeting},
Best regards
""",
r'^(dynamic greeting|email greeting)$',
85, {
    'command_flags': re.IGNORECASE,
    'cache': False,
    'on_match_exec': [
        SL5NET_AURA_PROJECT_ROOT
        / 'config' / 'maps' / 'plugins' / 'standard_actions'
        / 'time_and_greetings' / 'time_greeting.py',
    ],
    'greeting_slots': (
        (5, 11, ('Good morning',)),
        (11, 18, ('Hello',)),
        (18, 22, ('Good evening',)),
        (22, 5, ('Good night',)),
    ),
}),
```



