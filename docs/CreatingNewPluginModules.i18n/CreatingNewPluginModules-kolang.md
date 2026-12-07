> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

새로운 플러그인 모듈 만들기 (docs/CreatingNewPluginModules.md)

우리의 프레임 워크는 강력한 자동 발견 시스템을 사용하여 규칙 모듈을로드합니다. 이것은 수동으로 모든 새로운 성분을 등록하지 않고 간단하고 깨끗한 명령의 새로운 세트를 추가합니다. 이 가이드는 생성, 구조 및 사용자 정의 모듈을 관리하는 방법을 설명합니다.

핵심 개념: 폴더 기반 모듈

모듈은 `config/maps/` 디렉토리 내 폴더입니다. 시스템은 자동으로이 디렉토리를 스캔하고 각 하위 폴더를 loadable 모듈로 취급합니다.

Module 제작 단계별 가이드

> ** Quick Tip (`Ctrl+N` in Interactive Rule Search):** 리눅스에서, 당신은 `run_rule.sh` / `search_rules.sh`에서 `Ctrl+N`를 눌러 `config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py`의 현재 프롬프트에서 창경 블루 프린트 규칙을 자동 생성 할 수 있습니다 (`__init__.py` 파일, `_common_meta` 및 `# EXAMPLE:` 포함) 및 편집기에서 직접 엽니 다. [Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-kolang.md)를 참조하십시오.

이 단계를 따라 새로운 모듈을 만들기 위해 예를 들어, 특정 게임의 매크로를 잡아.

**1. 지도 디렉토리로 이동 * *
   프로젝트의 `config/maps/` 폴더에 있는 모든 규칙 단위.

모듈 폴더 만들기 * *
   새 폴더 만들기. 이름은 공백(예, `my_game_macros`, `custom_home_automation`) 대신 작성하고 사용해야 합니다.

언어 폴더 추가 (문자 단계)**
   새 모듈 폴더 안에 지원하려는 각 언어에 대한 하위 폴더를 만들 수 있습니다.

   *   **네이밍 컨벤션:** 이 하위 폴더의 이름은 ** 유효한 언어 로컬 코드**입니다. 시스템은이 이름을 사용하여 활성 언어에 대한 올바른 규칙을로드합니다.
   *   ** 정확한 예:** `de-DE`, `en-US`, `en-GB`, `pt-BR`
   *   ** 보증:** `german` 또는 `english_rules`와 같은 비표준 이름을 사용하는 경우 시스템은 폴더를 무시하거나 별도의 비 언어 별 모듈로 치료합니다.

규칙 파일 추가 * *
   규칙 파일을 배치하십시오 (예 : `FUZZY_MAP_pre.py`) 적절한 언어 하위 폴더. 시작하는 가장 쉬운 방법은 템플릿으로 사용하기 위해 기존 언어 모듈 폴더의 내용을 복사하는 것입니다.

### 예제 디렉토리 구조

```
config/
└── maps/
    ├── standard_actions/      # An existing module
    │   ├── de-DE/
    │   └── en-US/
    │
    └── my_game_macros/        # <-- Your new custom module
        └── de-DE/             # <-- Language-specific rules
            └── FUZZY_MAP_pre.py

        ├── __init__.py        # <-- Important: This Empty File must be in every Folders!!
            
```

구성의 모듈 관리

시스템은 최소한의 구성을 요구하도록 설계되었습니다.

Enabling Modules (기본값)

모듈은 기본적으로 ** 사용 가능 모듈 폴더가 `config/maps/`에 존재함에 따라 시스템은 그것을 발견하고 규칙을로드합니다. ** 새 모듈을 활성화하기 위해 설정 파일을 추가 할 필요가 없습니다. 호텔지도

모듈 분리

모듈을 비활성화하려면 설정 파일 내에서 `PLUGINS_ENABLED` 사전에 입력하고 `False`에 값을 설정해야합니다.

(선택) True/False를 위해, 당신은 또한 1/0를 사용할 수 있습니다. 그러나, 이것은 uncommon이고 readability를 감소시킬 수 있습니다.

**Example (`config/settings.py`) : *
```python
# A dictionary to explicitly control the state of modules.
# The key is the path to the module relative to 'config/maps/'.
PLUGINS_ENABLED = {
    "empty_all": False,

    # This module is explicitly enabled.
    "git": True,

    # This module is also enabled. Second Parameter is per default True. Not False means True.
    # "wannweil": False,

    # This module is explicitly disabled.
    "game": False,

    # This module is disabled by other rule
    "game/game-dealers_choice": True,

    # This module is disabled by other rule
    "game/0ad": True,
}


```
중요한 디자인 노트

*   **기본적인 행동: 입장 동등한 `True`* *
    모듈이 `PLUGINS_ENABLED` 사전에 나열되지 않은 경우, 기본적으로 **active**로 간주됩니다. 이 디자인은 구성 파일을 깨끗하게 유지하므로 예외를 나열해야합니다.

*   이메일 *
    구성 시스템은 값이 활성화되지 않고 모듈 키를 나열하는 것을 이해합니다. 예를 들어, `"wannweil"`를 사전에 추가하면 `"wannweil": True`를 추가합니다. 이 모듈을 활성화하기 위한 편리한 단축키를 제공합니다.
    
    (선택) True/False를 위해, 당신은 또한 1/0를 사용할 수 있습니다. 그러나, 이것은 uncommon이고 readability를 감소시킬 수 있습니다.

*   ** 부모 모듈 활성화:** 의도한 행동은 부모 모듈을 비활성화하는 것입니다.          
    자동으로 모든 자녀 모듈과 언어 폴더를 비활성화합니다. 예를 들어, `"standard_actions": False`를 설정하면 `de-DE`와 `en-US`가 로딩 중입니다. (27.10.'25 Mon)
    
*   ** 전화번호 *
    목표는이 시스템을 더 강화하는 것입니다. 예를 들어, 부모가 비활성화되어 있거나 더 복잡한 상속 규칙을 소개하는 경우에도 자녀 모듈 설정에 대한 방법을 제공합니다. (27.10.'25 월)


    
    
    
t1- 이 문서 섹션에서 직접 음성 명령을 통해 제어를 강조하는 것이 훨씬 더 사용자 친화적이며 편리합니다 [1].

t2- 우리는 키 또는 음성 제어 명령의 명확한 설명과 초안을 확장 (예 : "Aura, 켜기 / 학습 모드 끄기"와 같은) `toggle_learning.py`가 오프 및 소득 동물을 자동화하는 방법을 설명합니다 [2].


학습 모드 활성화 (Unique Training)

"Learning Mode"가 활성화되면 사용자 정의 모듈을 자동으로 인식 할 수없는 구문을 배울 수 있도록 `FUZZY_MAP_pre` 목록의 ** 아주 하단 **에서 catch-all 규칙을 추가 할 수 있습니다.

이 규칙은 파일 일치의 다른 특정 규칙이 없을 때 일치하는 훈련 플러그인을 호출합니다.

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

훈련 플러그인은 `f'{str(__file__)}'`를 사용하여 파일을 찾아 자동으로 첫 번째 사용 가능한 규칙 그룹에 인식 된 구문을 추가합니다 (주요 명령 그룹과 같습니다).

음성 명령을 통해 학습 모드를 견인

파일을 수동으로 편집하는 대신, 이 기능을 관리하는 가장 편안한 방법은 내장 음성 명령을 통해:

*   **할 수 있습니다:** 말 *"Aura, 학습 모드"* 또는 *"Aura, 시작 학습 모드"*.
*   **장애:** Say *”Aura, Learning mode off”* or *”Aura, Stop Learning mode”*.

이 명령은 장면 뒤에 `toggle_learning.py`를 트리거합니다. 자동으로 댓글이나 활성 맵 파일에서 캐치 모든 줄을 복제합니다.
    
    
    
    
팁 : regex 패턴을 정의 한 후, `python3 tools/map_tagger.py`를 실행하여 CLI 도구에 대한 검색 가능한 예를 자동으로 생성합니다. 자세한 내용은 [Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-kolang.md) 참조. *

