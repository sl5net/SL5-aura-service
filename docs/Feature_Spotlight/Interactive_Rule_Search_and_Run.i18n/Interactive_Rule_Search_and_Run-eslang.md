> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Búsqueda e Ejecución Interactiva de Reglas

Este foco destaca el sistema interactivo de búsqueda y ejecución de reglas, que conecta comandos de voz, navegación en vivo y ejecución instantánea.

## Funciones principales
[1] **Búsqueda en vivo de panel dual (`fzf`):** El panel izquierdo filtra archivos de reglas; El panel derecho muestra una vista previa del contexto de línea a través de `preview_rule.py`.
[2] **Ejecuciones instantáneas (`Enter` / `Ctrl+R`):** Ejecuta el comando de destino extraído instantáneamente a través de `run_palette_command.py` en segundo plano.
[3] **Edición directa (`Ctrl+E`):** Inicia el editor (CudaText con `@line`, Kate/VS Code con `--line`) directamente en la línea de destino.
[4] **Tecla de acceso rápido de ventana flotante:** Vinculado a `Super+S` para un flujo de trabajo rápido e integrado en el escritorio.
[5] **Controlado por comandos de voz:** Numerosos comandos de voz preconfiguran patrones de búsqueda en `search_rules.sh` para búsquedas rápidas y específicas.
[6] **Creación de regla de modelo (`Ctrl+N`):** Crea o agrega una regla de modelo `FUZZY_MAP_pre.py` con alcance de ventana (con `__init__.py`, `_common_meta`, `only_in_windows` y `# EXAMPLE:`) desde el mensaje actual en `config/maps/_privat/quick_rules/<app>/<lang>/` y la abre en su editor.
[7] **Reglas fijadas por contexto (`⭐[APP]`):** En `run_rule.sh`, hasta 3 reglas `only_in_windows` de ventana activa (priorizadas por el historial de ejecución reciente) están marcadas con `⭐[APP]` y fijadas en la parte superior cuando la consulta está vacía.

## Soporte multiplataforma
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** Implementación completamente funcional con seguimiento de historial y operaciones de portapapeles (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Herramienta complementaria que proporciona capacidades de búsqueda ligera en la terminal.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




