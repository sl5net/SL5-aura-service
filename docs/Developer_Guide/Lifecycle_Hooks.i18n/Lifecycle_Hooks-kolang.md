> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Aura SL5 후크: 추가됨

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'on_file_load'
HOOK_RELOAD = 'on_reload'
HOOK_UPSTREAM = '폴더_변경'
HOOK_TICK = 'on_tick'

on_folder_change() 및
on_reload()는 핫 리로드 후 로직을 트리거합니다. 복잡한 패키지에 대해 secure_packer.py와 같은 상위 스크립트에 대한 "데이지 체인" 실행에 이를 사용합니다.

# 개발자 가이드: 플러그인 수명 주기 후크

Aura SL5를 사용하면 플러그인(맵)이 모듈 상태가 변경될 때 자동으로 실행되는 특정 "후크"를 정의할 수 있습니다. 이는 **Secure Private Map** 시스템과 같은 고급 작업 흐름에 필수적입니다.

## `on_folder_change` 후크 후크

`on_folder_change` 후크 감지를 구현했습니다. 이제 리로더가 디렉토리를 검색합니다.

## `on_reload()` 후크

`on_reload()` 함수는 모든 맵 모듈에서 정의할 수 있는 선택적 함수입니다.

### 행동
*   **트리거:** 모듈이 성공적으로 **핫 리로드**(파일 수정 + 음성 트리거)된 직후에 실행됩니다.
*   **컨텍스트:** 기본 애플리케이션 스레드 내에서 실행됩니다.
*   **안전성:** `try/except` 블록으로 포장됩니다. 여기에 오류가 기록되지만 애플리케이션이 **충돌하지 않습니다**.

### 사용 패턴: "데이지 체인"
개인 지도와 같은 복잡한 패키지의 경우 하위 파일이 많이 있는 경우가 많지만 중앙 스크립트(`secure_packer.py`) 하나만 논리를 처리해야 합니다.

후크를 사용하여 작업을 위쪽으로 위임할 수 있습니다.

```python
# Example: Delegating logic to a parent script
import importlib.util
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def on_reload():
    """
    Searches for 'secure_packer.py' in parent directories and executes it.
    """
    logger.info("🔄 Map modified. Triggering packer...")
    
    current_path = Path(__file__).resolve()
    search_dir = current_path.parent
    packer_script = None

    # Search upwards (max 4 levels)
    for _ in range(4):
        candidate = search_dir / "secure_packer.py"
        if candidate.exists():
            packer_script = candidate
            break
        if search_dir.name in ["maps", "config"]: break
        search_dir = search_dir.parent

    if packer_script:
        try:
            # Dynamic Import & Execution
            spec = importlib.util.spec_from_file_location("packer_dyn", packer_script)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            if hasattr(module, 'on_reload'):
                module.on_reload()
        except Exception as e:
            logger.error(f"❌ Failed to run packer: {e}")
```

## 시작 후크: `on_plugin_load()` 및 `on_file_load()`

*   **트리거:** `load_maps_for_language()` 동안 Aura 프로세스당 한 번씩 실행됩니다(`state_manager.py`의 PID 잠금 파일로 보호됨).
*   **자동 시작:** `main.py`는 모델 로드 직후 초기 `'Program loaded'` 패스를 트리거하므로 `on_plugin_load()`는 Aura 시작 시 자동으로 실행됩니다.

## 주기적 후크: `on_tick()`

*   **트리거:** `run_tick_hooks()`를 통해 `scripts/py/func/main.py`의 메인 루프에서 주기적으로(~5초 간격) 호출됩니다.
*   **사용 사례:** 알람, 타이머, 미리 알림 또는 가벼운 주기적인 상태 확인.
*   **안전 및 수명주기:**
    *   `try/except`로 래핑되어 플러그인 오류가 트리거 처리를 방해하지 않습니다.
    *   자체 테스트(`AURA_SELF_TEST_RUNNING=1` 또는 `core_logic_self_test_FILE_is_running`) 중에는 자동으로 건너뜁니다.
    *   `PLUGINS_ENABLED`, `RULES_EXCLUDE` 및 `map_reloader.py`를 통한 핫 리로드를 존중합니다.
    *   **중요:** `on_tick()`를 빠르고 차단되지 않게 유지하세요. 작업이 차단될 수 있는 경우 백그라운드 스레드를 생성합니다.

## 플러그인 지속성 및 크로스 플랫폼 TTS

*   **데이터 저장:** `data/<plugin_name>/`에 영구 플러그인 상태를 저장합니다(`get_aura_project_root()`를 통해 해결됨).
*   **음성 출력(TTS):** `scripts/py/func/audio_manager.py`의 `speak_inclusive_fallback(text_to_speak, language_code)`를 사용합니다(Linux `espeak`/`espeak-ng`, Windows PowerShell SAPI 및 macOS `say`를 비동기식으로 지원).
