> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# AURA 검토 스크래치패드

dictated text를 대상 창에 삽입하기 전에 언어 도구 제안을 검사하고 적용하기위한 검토 버퍼.

## 컨트롤 & 단축키

## 단축 모드 (`Tab` 사이클)
`Tab` (게시된 경우)를 누르거나 `[Tab: ...]` 버튼을 클릭하여 사이클 모드를 선택합니다.
- ** 직접 ** (`[Tab: 0-9]`) : `0`-`9`를 직접 누르십시오.
- **Alt** (`[Tab: Alt+0-9]`): `Alt+0`-`Alt+9` (OS의 `Option`)를 누릅니다.
- **NumPad ** (`[Tab: NumPad]`) : NumPad 자리 `0`-`9`를 누릅니다.

선택된 `shortcut_mode` 및 `enter_submits` 환경 설정은 `data/_scratchpad/state.json`에서 지속됩니다.

### 건의 & 활동 열쇠
- **`1`-`8` **: 대응 LanguageTool 제안 버튼을 적용 (또한 마우스로 클릭; 버튼은 여러 행을 통해 자동으로 포장).
- **`9` (`All`) **: 각 경기의 첫 번째 교체를 적용합니다. 힌트 버튼 옆에있는 상단 헤더 행에 표시하면 1 개 이상의 교체 가능한 일치가 존재합니다.
- **`0` (`All & Inject`) **: 각 경기의 첫 번째 교체를 적용, 텍스트를 주입, 닫기. 일치가 존재하지 않을 때, 헤더는 `Alt+0: Inject`를 `alt` 모드 또는 `Inject & Close`를 다른 모드에서 표시합니다.
- **`Enter` / `Ctrl+Enter` (`Cmd+Enter` on macOS) ** : `Enter`가 새 라인을 제출하거나 삽입 여부를 토글 상단 힌트 버튼을 클릭합니다.
- **`Esc` / `Discard` **: 주입 없이 scratchpad를 닫으십시오.

## Routing & 규칙 Behavior
- **Setting**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, `DEV_MODE = 1` 경우에도 활성; `AURA_SELF_TEST_RUNNING`에서 우회) 및 `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` | `"async"` | `"skip"`).

- **`FUZZY_MAP_pre` 풀 매치 **: Scratchpad를 우회하고 직접 주사합니다 (명령 및 양식 필드에 사용).
- ** 일반 연설 및 `FUZZY_MAP`**: 검토 모드가 활성화 될 때 Scratchpad에 열거나 부록합니다.
- **CLI / API (`output_dir_override`) **: `/process_cli` 요청 bypass Scratchpad 및 쓰기 출력 파일 직접.

## 크로스 플랫폼 노트
- **모니터 키** (`scripts/py/func/scratchpad/modifier_state.py`): Pure `is_ctrl_pressed` 및 `is_alt_pressed` 도우미 지도 `Control` 및 `Alt` 플랫폼당 (Linux `Mod1` Alt, Windows `0x20000` NumLock `0x0008`, macOS `0x0008` 명령을 Ctrl 및 `0x0010` 옵션으로 지정하는 동안 Alt).
- ** 버튼 색상** (`scripts/py/func/scratchpad/create_action_button.py`): `tk.Button`가 Linux/Windows에서 변경되지 않고, macOS에서 clickable/hoverable `tk.Label`를 사용하므로 Aqua Tk에서 어두운 테마 색상을 읽을 수 있습니다.
- **UI 폰트 ** (`scripts/py/func/scratchpad/ui_font.py`) : 순수 `resolve_ui_font_family` 및 `get_ui_font` 헬퍼는 Linux, Windows의 `"Segoe UI"` 및 macOS의 `"Helvetica"`에 `"Sans"`를 반환합니다.
- macOS 및 Windows 코드 경로는 단위 테스트를 위한 명시된 `platform` 매개 변수를 통해 분리되고 그 운영 체제에서 실행되지 않았습니다.

## 알려진 제한
- ** 리눅스 / X11의 색상 이모티콘 렌더링 ** : X11의 Tcl/Tk `8.6.16`는 `tkinter.Text` 내부의 제한된 색상 이모티콘 렌더링을 가지고 있습니다. Non-BMP UTF-8 문자 (`U+1F5E3`와 같은)는 여전히 내부적으로 유지되고 대상 창에 올바르게 주사됩니다.

