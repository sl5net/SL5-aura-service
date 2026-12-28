> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# AURA Review Scratchpad

Revise el búfer para inspeccionar y aplicar sugerencias de LanguageTool antes de inyectar texto dictado en la ventana de destino.

## Controles &gt; Atajos

#### Shortcut Modes (ciclo `Tab`)
Presione `Tab` (cuando las sugerencias son visibles) o haga clic en el botón `[Tab: ...]` para los modos de ciclo:
- **Direct** (`[Tab: 0-9]`): presione `0`-`9` directamente.
- **Alt** (`[Tab: Alt+0-9]`): presione `Alt+0`-`Alt+9` (`Option` en macOS).
- **NumPad** (`[Tab: NumPad]`): presione NumPad digits `0`-`9`.

La preferencia `shortcut_mode` y `enter_submits` se mantienen en `data/_scratchpad/state.json`.

## Sugerencias &quot; Claves de acción
- **`1`-`8`**: Aplicar el botón de sugerencia de LanguageTool correspondiente (también clicable por ratón; los botones envuelven automáticamente a través de múltiples filas).
- **`9` (`All`)**: Aplicar el primer reemplazo de cada partido. Se muestra en la fila superior del encabezado junto al botón de la pista sólo cuando existe más de un partido reemplazable.
- **`0` (`All & Inject`)**: Aplicar el primer reemplazo de cada partido, inyectar texto y cerrar. Cuando no existen coincidencias, el encabezado muestra `Alt+0: Inject` en modo `alt` o `Inject & Close` en otros modos.
- **`Enter` / `Ctrl+Enter` (`Cmd+Enter` en macOS)**: Inyecte y cierre (haga clic en el botón de insinuación de la parte superior izquierda para cambiar si `Enter` presenta o inserta una nueva línea).
- **`Esc` / `Discard`**: Cierra el arañazo sin inyección.

## Routing &apos; Rule Behavior
- **Configuración**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, activo incluso cuando `DEV_MODE = 1`; pasado por `AURA_SELF_TEST_RUNNING`) y `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` ANTE XINLINLINECODE7X ANTE `"skip"`).

- **`FUZZY_MAP_pre` full-match**: Bypasses Scratchpad e injects directly (useful for commands and form fields).
- **Normal speech &quot; `FUZZY_MAP`**: Abre o anexa a Scratchpad cuando el modo de revisión está habilitado.
- **CLI / API (`output_dir_override`)**: `/process_cli` pide bypass Scratchpad y escriba archivos de salida directamente.

## Cross-Platform Notes
- **Teclas de modificador** (`scripts/py/func/scratchpad/modifier_state.py`): Pure `is_ctrl_pressed` y `is_alt_pressed` ayudantes mapa `Control` y `Alt` por plataforma (Linux `Mod1` Alt, Windows `0x20000` Alt al ignorar NumLock `0x0008`, MacOS `0x0008` Command como Ctrl y `0x0010` Option como Alt.
- **Colores de botón** (`scripts/py/func/scratchpad/create_action_button.py`): Mantiene `tk.Button` sin cambios en Linux/Windows y utiliza un `tk.Label` clicable/hoverable en macOS para que los colores oscuros personalizados permanezcan legibles bajo Aqua Tk.
- **UI fonts** (`scripts/py/func/scratchpad/ui_font.py`): Pure `resolve_ui_font_family` and `get_ui_font` helpers return `"Sans"` on Linux, `"Segoe UI"` on Windows, and `"Helvetica"` on macOS.
- macOS y Windows code paths se separan a través de un parámetro explícito `platform` para pruebas unitarias y aún no han sido probados en estos sistemas operativos.

## Known Limitations
- **Rendición emoji en color Linux/X11**: Tcl/Tk `8.6.16` en X11 tiene una reproducción de emoji de color limitado dentro de `tkinter.Text`, dependiendo del retroceso de fontconfig. Los caracteres UTF-8 no BMP (como `U+1F5E3`) todavía se conservan internamente y se inyectan correctamente en la ventana de destino.

