> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

## Creando Nuevos Módulos de Plugin ( docs/CreatingNewPluginModules.md )

Nuestro marco utiliza un sistema de auto-descubrimiento potente para cargar módulos de reglas. Esto hace que agregar nuevos conjuntos de comandos sea simple y limpio, sin necesidad de registrar manualmente cada nuevo componente. Esta guía explica cómo crear, estructurar y gestionar tus propios módulos personalizados.

### El concepto central: módulos basados en carpetas

Un módulo es simplemente una carpeta dentro del directorio `config/maps/`. El sistema escanea automáticamente este directorio y trata cada subcarpeta como un módulo cargable.

Guía paso a paso para crear un módulo

> **Tip rápido (`Ctrl+N` en Búsqueda de Reglas Interactivas):** En Linux, puede pulsar `Ctrl+N` en `run_rule.sh` / `search_rules.sh` para autogenerar una regla de planos de ventana desde su actual mensaje bajo `config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py` (incluyendo archivos `__init__.py`, `_common_meta` y `# EXAMPLE:`) y abrirlo directamente en su editor. Ver [Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-eslang.md).

Siga estos pasos para crear un nuevo módulo, por ejemplo, para mantener macros para un juego específico.

**1. Navegar al Directorio de Mapas *
   Todos los módulos de reglas residen en la carpeta `config/maps/` del proyecto.

Crear su carpeta de módulos *
   Cree una nueva carpeta. El nombre debe ser descriptivo y utilizar subraya en lugar de espacios (por ejemplo, `my_game_macros`, `custom_home_automation`).

Añadir Subcarpetas de lenguaje (Paso crítico)**
   Dentro de su nueva carpeta de módulos, debe crear subcarpetas para cada idioma que desee soportar.

   *   ** Convención sobre la nominación:** Los nombres de estos subcarpetas **Debe ser códigos válidos de lectura de idiomas**. El sistema utiliza estos nombres para cargar las reglas correctas para el lenguaje activo.
   *   ** Ejemplos de correspondencia:** `de-DE`, `en-US`, `en-GB`, `pt-BR`
   *   *Advertencia* Si utiliza un nombre no estándar como `german` o `english_rules`, el sistema ignorará la carpeta o la tratará como un módulo separado y no específico para el lenguaje.

Agregar sus archivos de reglas *
   Coloque los archivos de reglas (por ejemplo, `FUZZY_MAP_pre.py`) dentro del subcarpeta de lenguaje apropiado. La forma más fácil de empezar es copiar el contenido de una carpeta del módulo de lenguaje existente para usar como plantilla.

### Estructura de directorio de ejemplo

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

### Gestión de módulos en la configuración

El sistema está diseñado para requerir una configuración mínima.

#### Activación de módulos (por defecto)

Los módulos están **habilitados por defecto**. Siempre que exista una carpeta de módulos en `config/maps/`, el sistema la encontrará y cargará sus reglas. **No necesitas agregar una entrada en tu archivo de configuración para habilitar un nuevo módulo.**

#### Deshabilitando módulos

Para desactivar un módulo, debe agregar una entrada para él en el diccionario `PLUGINS_ENABLED` dentro de su archivo de configuración y establecer su valor en `False`.

(Opcional) Para Verdadero/Falso, también puedes usar 1/0. Sin embargo, esto es poco común y puede reducir la legibilidad.

**Ejemplo (`config/settings.py`):**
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
Notas de diseño importantes

*   **Comportamiento predeterminado: No Entry Equals `True`* *
    Si un módulo no aparece en el diccionario `PLUGINS_ENABLED`, se considera **activo** por defecto. Este diseño mantiene limpio el archivo de configuración, ya que sólo necesita enumerar las excepciones.

*   Shorthand for Enabling *
    Su sistema de configuración también entiende que la inclusión de una clave del módulo sin un valor implica que está habilitada. Por ejemplo, añadir `"wannweil"` al diccionario es el mismo que añadir `"wannweil": True`. Esto proporciona un acceso rápido conveniente para los módulos habilitantes.
    
    (Opcional) Para True/False, también puede utilizar 1/0. Sin embargo, esto es poco común y puede reducir la legibilidad.

*   **Disabling Parent Modules:** El comportamiento previsto es que desactivar un módulo padre debe          
    deshabilita automáticamente todos sus módulos infantiles y subcarpetas de idiomas. Por ejemplo, el establecimiento de `"standard_actions": False` debe impedir que se cargue tanto `de-DE` como `en-US`. (27.10.'25 Mon)
    
*   # Goal #
    El objetivo es mejorar aún más este sistema. Por ejemplo, proporcionar una manera de que se respeten los ajustes de los módulos infantiles, incluso si el padre está discapacitado, o introducir reglas de herencia más complejas. (27.10.'25 Mon)


    
    
    
t1- Es mucho más fácil de usar y conveniente destacar el control a través de los comandos de voz directamente en esta sección de documentación [1].

t2- Ampliamos el borrador con una descripción clara de los comandos clave o control de voz (como “Aura, encender / apagar el modo de aprendizaje”) y brevemente explicamos cómo `toggle_learning.py` automatiza el animal de salida y ingreso [2].


Facilitación del modo de aprendizaje (entrenamiento sin igual)

Para permitir que su módulo personalizado aprenda automáticamente frases no reconocidas cuando el "Modo de aprendizaje" está activo, puede anexar una regla de captura en la parte inferior **muy inferior** de su lista `FUZZY_MAP_pre`.

Esta regla invoca el plugin de entrenamiento sin igual cuando ninguna otra regla específica en su archivo coincide:

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

El plugin de entrenamiento utiliza `f'{str(__file__)}'` para localizar su archivo y anexar automáticamente la frase no reconocida al primer grupo de reglas disponibles (como su grupo principal de comandos).

Toggling the Learning Mode via Voice Commands

En lugar de editar archivos manualmente, la forma más cómoda de gestionar esta función es mediante comandos de voz incorporados:

*   **Para habilitar:** Diga *"Aura, modo de aprendizaje en"* o *"Aura, comienza el modo de aprendizaje"*.
*   **Para deshabilitar:** Diga *"Aura, modo de aprendizaje"* o *"Aura, deja de aprender modo"*.

Estos comandos disparan `toggle_learning.py` detrás de las escenas, que automáticamente comenta o descompone las líneas de captura a través de sus archivos de mapa activos.
    
    
    
    
Consejo: Después de definir los patrones de regex, ejecute `python3 tools/map_tagger.py` para generar automáticamente ejemplos de búsqueda de las herramientas CLI. Ver [Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-eslang.md) para más detalles. *

