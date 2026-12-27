> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../FuzzyMapRuleGuide.md).*

# FUZZY_MAP 규칙 가이드

## 규칙 형식

```python
('replacement', r'regex_pattern', threshold, {'command_flags': re.IGNORECASE})
```

| 위치 | 이름 | 설명 |
|---|---|---|
| 1 | 교체 | 규칙이 일치한 후의 출력 텍스트 |
| 2 | 패턴 | 일치시킬 정규식 또는 퍼지 문자열 |
| 3 | 임계값 | 정규식 규칙의 경우: 무시됩니다. 퍼지 규칙의 경우: 최소 일치 점수(0–100) |
| 4 | 옵션 | 선택적 사전(아래 "옵션 참조" 참조). `0`를 사용하거나 기본값으로 생략 |


### 파일 기반 교체
`replacement`가 `FILE4REPLACEMENT_ALLOWED_PREFIXES`에 구성된 접두사로 시작하는 경우
(기본값: `-` 또는 `.`), Aura는 이를 파일 이름으로 처리하고
리터럴 문자열을 사용하는 대신 플러그인의 디렉터리를 사용합니다. 이는 비밀(비밀번호,
API 키)를 소스 코드에서 가져옵니다.
자세한 내용은 [File_Based_Replacement.md](../Feature_Spotlight/Secure_Private_Maps/File_Based_Replacement.i18n/File_Based_Replacement-kolang.md)를 참조하세요.

### 원시 교체
기본적으로(`False`) 대체 문자열은 Python의 `re.sub()`에 의해 처리됩니다. 이는 `\1` 또는 `\2`와 같은 정규식 역참조를 사용하여 캡처된 그룹(예: `(r'\1', r'(\d)\s+(?=\d)', 95)`)을 삽입하도록 지원합니다.
대체 항목이 여러 줄 문자열이거나 이스케이프되지 않은 백슬래시(예: 코드 템플릿 또는 경로)를 포함하고 있는 그대로 정확하게 유지되어야 하는 경우 옵션 사전에서 `'raw_replacement': True`를 활성화하세요.
```python
(System_Instructions, r'^(system instructions)$', 10, {'command_flags': re.IGNORECASE, 'raw_replacement': True})
```

### 사용 가능한 사용자 구성 옵션:

*   **`command_flags`** (정수): 패턴 컴파일 중에 사용되는 Regex 플래그입니다.
    *예:* `{'command_flags': re.IGNORECASE}`
*   **`raw_replacement`**(부울): `True`인 경우 대체 텍스트는 순수 문자열 리터럴로 처리되며 Python의 `re.sub` 백슬래시 구문 분석을 통해 무시됩니다. 이스케이프 처리되지 않은 백슬래시(`\`)가 있는 문자열이나 여러 줄 프롬프트에 매우 중요합니다.
    *예:* `{'raw_replacement': True}`
*   **`cache`** (부울): AURA 결과 캐시를 토글합니다. 동적 출력(예: 현재 시간, 무작위 농담)을 생성하는 규칙의 경우 `False`로 설정하여 모든 일치에서 새로 평가되도록 합니다.
    *예:* `{'cache': False}`
*   **`skip_list`**(문자열 목록): 이 규칙이 일치할 때 건너뛸 후처리 파이프라인 모듈을 지정합니다.
    *예:* `{'skip_list': ['LanguageTool']}`(문법 검사 건너뛰기)
*   **`only_in_windows`**(정규식 문자열 목록): 활성 창 제목이 지정된 패턴 중 하나와 일치하는 경우에만 트리거되도록 규칙을 제한합니다.
    *예:* `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   **`exclude_windows`**(정규식 문자열 목록): 활성 창 제목이 지정된 패턴 중 하나와 일치하는 경우 규칙이 트리거되지 않도록 합니다.
    *예:* `{'exclude_windows': [r'Terminal', r'Claude']}`
*   **`window_ignore_case`**(부울): 창 일치(`only_in_windows` / `exclude_windows`)가 대소문자를 구분하지 않고(`True`) 또는 대소문자를 구분하여(`False`) 평가되는지 여부를 제어합니다. 생략하면 `config/settings.py`의 전역 설정 `LOWERCASE_WINDOW_TITLES`로 대체됩니다.
    *예:* `{'window_ignore_case': False}`
*   **`on_match_exec`** (경로/문자열 개체 목록): 이 규칙이 일치할 때 실행되어야 하는 스크립트/플러그인에 대한 경로입니다(포괄 및 대체 규칙에서 많이 사용됨).
    *예:* `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   **`greeting_placeholder`**(선택적 문자열, 기본값 `"{greeting}"`): 자리 표시자가 `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`로 대체되었습니다. 인사말이 동적으로 업데이트되도록 `'cache': False`를 설정합니다. 자세한 내용은 `docs/advanced-scripting.md`를 참조하세요.
*   **`greeting_slots`** (`(start_hour, end_hour, candidates)`의 선택적 튜플/목록): 시간 범위(0-23, `(22, 5, ...)`와 같은 자정 순환 지원). `candidates`는 단일 문자열이거나 무작위 선택을 위한 시퀀스일 수 있습니다.
*   **`exclude_rules`**(문자열/딕셔너리 목록): 조건(세션, 시간 초과, 이벤트, 창 기반)으로 범위가 지정된 다른 규칙(플러그인 폴더 경로로 식별됨)을 일시적으로 비활성화합니다. 아래의 "제외 규칙"을 참조하세요.
    *예:* `{'exclude_rules': [r'!game/0ad*@while_window:0\s+A\.?D']}`

## 제외 규칙(`exclude_rules`)

다른 규칙 그룹을 일시적으로 비활성화합니다(해당 플러그인으로 식별됨).
폴더 경로) 범위 조건이 유지되는 동안. 비활성화에 관한 내용입니다.
*기타* 규칙, 이 규칙의 자체 창을 제한하지 않음 — 참조
`only_in_windows` / `exclude_windows`입니다.

### 패턴 구문

| 접두사/양식 | 의미 |
|---|---|
| (없음) | `*`, `?` 또는 `[`가 포함된 경우 Glob(`fnmatch`); 그렇지 않은 경우에는 정확한 일치 또는 경로 접두어 일치 |
| `!` | 일치를 무효화합니다. 제외된 키를 다시 허용하는 예외 |
| `re:` | 나머지는 glob이 아닌 Python 정규식(`re.search`)으로 처리 |
| `plugins/` 세그먼트 | 선택 사항 - `game/0ad*`와 `plugins/game/0ad*`는 동일합니다. 선행 `plugins/` 폴더는 항상 내부적으로 제거됩니다. |


### 범위 접미사(`@...`)

| 범위 | 사전 키 | 의미 |
|---|---|---|
| `session`(기본값) | `scope: "session"` | 전체 Aura 세션 동안 활성 |
| `once` | `scope: "once"` | 한 번 적용한 후 폐기됨 |
| `timeout:<seconds>` | `timeout: <seconds>` | N초 후에 만료됨 |
| `event:<name>` | `event: "<name>"` | 다음 일치 이벤트에 만료 |
| `until_window:<regex>` | `until_window: "<regex>"` | 활성 창 제목이 `<regex>`와 일치하면 만료됩니다 |
| `while_window:<regex>` | `while_window: "<regex>"` | 창 제목이 `<regex>`와 일치하는 동안에만 활성화 |

`while_window` 제외에는 짧은 유예 기간(현재 60초)이 적용됩니다.
생성 직후에 Aura가 확인하기 전에도 살아남습니다.
대상 창은 실제로 초점이 맞춰져 있습니다. 확인되면 삭제됩니다
해당 창에서 다른 곳으로 전환할 때만 가능합니다.

### 예

```python
{
    'exclude_rules': [
        r'!game/0ad*@while_window:0\s+A\.?D',
    ],
}
```

다음과 같은 제목의 창이 표시되는 동안 `game/0ad` 규칙 그룹을 비활성화합니다.
"서기 0년" 집중되어 있으며, 전환하면 다시 활성화됩니다.

⚠️ 범위 정규식은 **활성 창 제목**과 일치합니다. 그만큼
제외 패턴 자체가 **규칙의 폴더 기반 키**와 일치합니다 —
둘을 혼동하지 마십시오.

## 파이프라인 논리
- 규칙은 처리됩니다 ** top-down**

## 파이프라인 논리

- 규칙은 처리됩니다 ** top-down**
- **All** 일치하는 규칙은 적용됩니다 (큐멀티)
- ** 풀매치** (`^...$`)는 즉시 파이프라인을 중지합니다.
- Earlier 규칙은 나중에 규칙에 우선 순위가 있습니다.

## 일반적인 패턴

### 한 단어 일치 (word boundary)
```python
('Python', r'\bpython\b', 0, {'command_flags': re.IGNORECASE})
```

### 일치 다수 변종
```python
('OpenAI', r'\bopen\s*ai\b', 0, {'command_flags': re.IGNORECASE})
```

### Fullmatch – 파이프라인을 중지
```python
('hello koan', r'^.*$', 0, {'command_flags': re.IGNORECASE})
```
⚠️ 이 경기 ** 모두**. 파이프 라인은 여기. 초기 규칙은 여전히 우선 순위가 있습니다.

### 입력의 일치 시작
```python
('Note: ', r'^notiz\b', 0, {'command_flags': re.IGNORECASE})
```

### 일치 정확한 구문
```python
('New York', r'\bnew york\b', 0, {'command_flags': re.IGNORECASE})
```

## 파일 위치

| 파일 | 단계 | 설명 |
|---|---|---|
| `FUZZY_MAP_pre.py` | 사전 언어 도구 | 맞춤 검사 전에 적용 |
| `FUZZY_MAP.py` | 포스트-LanguageTool | 주문 확인 후 적용 |
| `PUNCTUATION_MAP.py` | 사전 언어 도구 | 퓨전 규칙 |


## 팁

- ** 별 ** 규칙 ** 일반 ** 하나
- `^...$` Fullmatch를 사용하면 추가 처리를 중지 할 수 있습니다.
- `FUZZY_MAP_pre.py`는 spell 검사의 앞에 개정을 위해 이상적입니다
- Aura 콘솔에서 `s your test input` 테스트 규칙
- 백업은 `.peter_backup`로 자동으로 생성됩니다.

## 예제

```python
FUZZY_MAP_pre = [
    # Correct a common STT mistake
    ('Raspberry Pi', r'\braspberry\s*pie?\b', 0, {'command_flags': re.IGNORECASE}),

    # Expand abbreviation
    ('zum Beispiel', r'\bzb\b', 0, {'command_flags': re.IGNORECASE}),

    # Stop pipeline for testing
    # ('test koan', r'^.*$', 0, {'command_flags': re.IGNORECASE}),
]
```

## 첫 번째 규칙 — 단계별

1. `config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py`를 여십시오
2. `FUZZY_MAP_pre = [...]` 내부 규칙 추가
3. 저장 - Aura 다시로드, 다시 시작 필요
4. 트리거 구문을 수정하고 불을 볼 수 있습니다.


## 권장 파일 구조

규칙을 넣어 ** ** 긴 코멘트 블록:
```python
# config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py
import re  # noqa: F401
# too<-from
FUZZY_MAP_pre = [
    ('My Rule', r'my rule', 0, {'command_flags': re.IGNORECASE}),
]
# ============================================================
# Longer explanations, task descriptions, notes...
# can be as long as needed — they go AFTER the rules.
# ============================================================
```

**왜?** Aura의 Auto-Fix는 파일의 첫번째 ~1KB만 스캔합니다.
규칙이 긴 헤더 후 나타나면 Auto-Fix는 찾을 수 없거나 수리 할 수 없습니다.
라인 1에 대한 경로 의견도 권장 — 그것은 인간이 신속하게 파일을 식별하는 데 도움이됩니다.

