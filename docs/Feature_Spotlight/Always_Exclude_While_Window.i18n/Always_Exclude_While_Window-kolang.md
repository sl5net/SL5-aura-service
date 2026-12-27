> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

# 창 트리거 제외

두 개의 모듈 레벨 속성은 플러그인의 자신의 규칙 파일을 선언하자
** 창 초점 **에서 순으로 활성화하는 포함 - 음성 없음
명령은 첫 번째 불을 가지고있다. 이것은 규칙 트리거의 간격을 닫습니다.
`exclude_rules` 옵션이 있습니다: `exclude_rules`는 한 번만 팔
운반 규칙은 실제로 일치 (예 : "start game" 음성
명령), 그래서 이미 실행 창으로 전환 (Alt-Tab,
마우스 클릭) 결코 팔을.

일반적인 사용 사례: silence plugins that will read out private data
(전화 번호, 우편 번호, 주소) 리터의 숫자로
특정 창 - public in-game chat와 게임, 예를 들어 — has
그 창이 어떻게 도달했는지에 관계없이 초점.

## 두 속성

| 대상 | 시세 | 시세 |
|---|---|---|
| `ALWAYS_EXCLUDE_WHILE_WINDOW` | 플러그인 자체 선언 | 창제 regexes |
| `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` | 모든 플러그인, glob/regex + `!`-negation | `exclude_rules`-syntax 문자열 목록 |

둘 다 동일한 파일에서 선언될 수 있습니다; 그들은 독립하고 합니다
관련 기사

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

간단한 형태. declaring 플러그인은 단지 자체를 제외하고
창 제목은 주어진 regexes 중 하나를 일치:

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

플러그인의 자신의 규칙이 특정에 불이 켜져서는 안됩니다.
윈도우 컨텍스트, 다른 사람이 영향을 받아야합니다.

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

일반 양식. 각 항목은 정확한 동일한 문자열 구문을 사용합니다.
`exclude_rules` 규칙 옵션 (`FuzzyMapRuleGuide.md` 참조) : 옵션
`!` negation, 선택적인 `re:` 접두사, glob 또는 regex 표적
패턴, `@while_window:<regex>` 범위 스핑. 만 항목
범위 `while_window`는 여기에 영광입니다 - 다른 범위의 suffixes
(`@once`, `@timeout:…`, ...)는 침묵적으로 무시됩니다.
닻에 규칙 실행.

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

이 excludes**every** 플러그인은 "0 A.D"와 같이 제목된 창입니다.
`game/0ad`를 제외하고는 초점을 맞추고 있습니다.
정확히 하나의 플러그인의 수당, "모든 것을 제외,
그런 다음 한 번 되돌아라.

## One 선언은 전체 플러그인 트리에 충분하다

대상 패턴은 각 규칙 파일의 계층에 대한 일치
열쇠 (`plugins/`의 밑에 그것의 폴더 경로), 이렇게 wildcard 같이
`game/0ad*`는 이미 하위 트리에 모든 규칙 파일을 다룹니다. 더 보기
선언은 ** 하나 ** 플러그인의 파일 (for
예를 들어 `start` 파일) - 모든 것에 반복 할 필요가 없습니다.
규칙 파일.

## 비하비어

- 모든 `process_text_in_background` 통화에 대해 확인 (voice or
  현재 창 제목을 비교하여 단말 입력 alike)
  모든 수집된 선언에 대하여.
- 즉시 활성화: 창이 이미 확인 된 이후
  감지 시간, 출시 기간이 없습니다 (동의
  규칙 트리거 `while_window` exclusion, 이는 짧은 은혜를 얻을
  실행 명령을 발급하는 사이 간격을 커버하는 기간
  창은 실제로 나타나는).
- 창이 왼쪽되면 자동으로 비활성화됩니다.
  규칙 트리거 `while_window`를 처리하는 동일한 pruning 논리
  관련 기사

## 불화

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

뒤에 오는 것 같이 선은 활성화를 확인합니다:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

## `exclude_rules`에 관계

`exclude_rules` ( 규칙 옵션)과이 두 속성은 공유
동일한 하부 exclusion 엔진 (`ACTIVE_RULE_EXCLUSIONS`,
`while_window` 범위, 창 변경에 대한 실행). 차이점은
*how* 예외는 팔을 얻게 됩니다: 규칙에 의해 발사, 또는 창에
혼자 초점. 둘 다 동일한 플러그인에 대 한 활성화 될 수 있습니다.
분쟁없이 시간.
