# Tab-Toggle:

# Alt: 1-9
## Alt+9 triggers all buttons

# Tab: 1-9
## 9 triggers all buttons

# NumPad: 1-9
## NumPad+9 triggers all buttons

## Routing & Rule Behavior
- **Settings**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, bypassed when `DEV_MODE` is enabled) and `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` | `"async"` | `"skip"`).
- **`FUZZY_MAP_pre` full-match**: Bypasses Scratchpad and injects directly (useful for commands and form fields).
- **Normal speech & `FUZZY_MAP`**: Opens or appends to Scratchpad when Review Mode is enabled.
- **CLI / API (`output_dir_override`)**: `/process_cli` requests bypass Scratchpad and write output files directly.

