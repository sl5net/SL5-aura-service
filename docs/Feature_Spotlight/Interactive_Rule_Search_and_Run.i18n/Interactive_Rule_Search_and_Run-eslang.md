> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Búsqueda e Ejecución Interactiva de Reglas

Este foco destaca el sistema interactivo de búsqueda y ejecución de reglas, que conecta comandos de voz, navegación en vivo y ejecución instantánea.

## Core Features
[1] **Búsqueda en vivo de papá (`fzf`):** Filtros de panel izquierdo regla de archivos; panel derecho muestra la vista previa line-contexto a través de `preview_rule.py`.
[2] ** Ejecuciones instantes (`Enter` / `Ctrl+R`):** Ejecuta el comando de destino extraído instantáneamente a través de `run_palette_command.py` en el fondo.
[3] ** Edición de textos (`Ctrl+E`):** Lanza el editor (CudaText con `@line`, Kate/VS Code con `--line`) directamente en la línea seleccionada.
[4] **Floating Window Hotkey:** Libra a `Super+S` para un flujo de trabajo rápido integrado por escritorio.
[5] **Voice-Command Powered:** Numerosos comandos de voz pre-configurar patrones de búsqueda en `search_rules.sh` para búsquedas rápidas y orientadas.
[6] ** Creación de reglas de diseño (`Ctrl+N`):** Crea o anexa una regla de planos `FUZZY_MAP_pre.py` (con `__init__.py`, `_common_meta`, `only_in_windows` y `# EXAMPLE:`) desde el impulso actual bajo `config/maps/_privat/quick_rules/<app>/<lang>/` y lo abre en su editor.

## Soporte multiplataforma
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** Implementación completamente funcional con seguimiento de historial y operaciones de portapapeles (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Herramienta complementaria que proporciona capacidades de búsqueda ligera en la terminal.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




