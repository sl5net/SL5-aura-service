> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# 탭-토글:

# 대체: 1-9
## Alt+9가 모든 버튼을 작동시킵니다

# 탭: 1-9
## 9개의 방아쇠 모든 단추

# NumPad: 1-9
## NumPad+9는 모든 단추를 방아쇠

## Routing & 규칙 Behavior
- **Setting**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, `DEV_MODE = 1` 경우에도 활성; `AURA_SELF_TEST_RUNNING`에서 우회) 및 `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` | `"async"` | `"skip"`).

- **`FUZZY_MAP_pre` 풀 매치 **: Scratchpad를 우회하고 직접 주사합니다 (명령 및 양식 필드에 사용).
- ** 일반 연설 및 `FUZZY_MAP`**: 검토 모드가 활성화 될 때 Scratchpad에 열거나 부록합니다.
- **CLI / API (`output_dir_override`) **: `/process_cli` 요청 bypass Scratchpad 및 쓰기 출력 파일 직접.

