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

### 사용 가능한 사용자 설정 옵션:

*   **`command_flags`** (integer): 패턴 컴파일 중에 사용되는 Regex 플래그.
    *폭:* `{'command_flags': re.IGNORECASE}`
*   **`raw_replacement`** (boolean): `True`의 경우, 교체 텍스트는 Python의 `re.sub` 백슬래시 패싱에 의해 순 문자열 리터로 처리됩니다. unescaped backslashes (`\`)와 멀티 라인 프롬프트 또는 문자열에 대한 Crucial.
    *예금:* `{'raw_replacement': True}`
*   **`cache`** (boolean) : AURA 결과 캐시를 토글합니다. 동적 출력 (예, 현재 시간, 임의 농담)을 생성하는 규칙에 대한 `False`로 설정하여 각 경기마다 신선도를 평가합니다.
    *예금:* `{'cache': False}`
*   **`skip_list`** (문자 목록): 이 규칙이 일치할 때 포스트 처리 파이프라인 모듈을 지정합니다.
    *Example:* `{'skip_list': ['LanguageTool']}` (skips 문법 검사)
*   **`only_in_windows` ** ( regex 문자열 목록): 활성 창 제목이 지정된 패턴 중 하나를 일치하면 규칙을 제한합니다.
    *예금:* `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   **`exclude_windows`** ( regex 문자열 목록): 활성 창 제목이 지정된 패턴 중 하나를 일치하면 트리거에서 규칙을 방지합니다.
    *예금:* `{'exclude_windows': [r'Terminal', r'Claude']}`
*   **`window_ignore_case`** (boolean): 윈도우 매칭 (`only_in_windows` / `exclude_windows`)가 감지 된 경우 (`True`) 또는 케이스 감지 (`False`)를 평가합니다. omitted 경우, `config/settings.py`의 글로벌 설정 `LOWERCASE_WINDOW_TITLES`로 돌아갑니다.
    *예금:* `{'window_ignore_case': False}`
*   **`on_match_exec`** ( 경로/문자 목록): 이 규칙이 일치할 때 실행해야 하는 스크립트/문자 경로 (캐치-all 및 fallback 규칙에 의해 크게 사용됨).
    *폭:* `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   **`greeting_placeholder`** (옵션 문자열, 기본 `"{greeting}"`): `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`로 대체된 Placeholder. `'cache': False`를 설정하여 역동적으로 인사 업데이트하십시오. 자세한 내용은 `docs/advanced-scripting.md` 참조.
*   **`greeting_slots`** (`(start_hour, end_hour, candidates)`의 선택적 튜플 / 목록) : 시간 범위 (0–23, `(22, 5, ...)`와 같은 자정 포장을 지원합니다). `candidates`는 단일 문자열 또는 무작위 선택의 순서일 수 있습니다.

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

