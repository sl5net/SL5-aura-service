> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

# Exclusiones de ventana

Dos atributos de nivel de módulos permiten que el propio archivo de regla de un plugin declare
exclusiones que se activan puramente de ** foco de ventana** — ninguna voz
El comando tiene que disparar primero. Esto cierra una brecha que la regla ha desencadenado
`exclude_rules` opción tiene: `exclude_rules` sólo brazos una vez que su
la regla de la carga ha coincidido (por ejemplo, una voz de "juego de arranque"
comando), así que cambiar en una ventana ya correda (Alt-Tab,
click del ratón) nunca lo arma.

Caso de uso típico: plugins de silencio que leerían datos privados
(números de teléfono, códigos postales, direcciones) como dígitos literales mientras que un
ventana específica — un juego con chat público en el juego, por ejemplo— tiene
enfoque, independientemente de cómo se llegó a esa ventana.

## Los dos atributos

Attribute ← Attribute Silencio
|---|---|---|
TEN `ALWAYS_EXCLUDE_WHILE_WINDOW` TENIDO Sólo el plugin declarante en sí TENIDO List of window-title regexes TEN
TEN `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` TEN cualquier plugin, a través de glob/regex + `!`-negation TENIDO List of `exclude_rules`-syntax strings

Ambos pueden ser declarados en el mismo archivo; son independientes y hacen
no interactuar.

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

Forma más simple. El plugin declarante se excluye solo mientras que el
título de ventana coincide con uno de los regexes dados:

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

Utilice esto cuando las propias reglas de un plugin no deben disparar en un
contexto de ventana, y nada más debe ser afectado.

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

Forma general. Cada entrada utiliza exactamente la misma sintaxis de cadena que la
`exclude_rules` opción de regla (ver `FuzzyMapRuleGuide.md`): una opción opcional
Negación `!`, un prefijo `re:` opcional, un objetivo de glob o regex
y un sufijo `@while_window:<regex>`. Sólo entradas
con el alcance `while_window` son honrados aquí - otros sufijos de alcance
(`@once`, `@timeout:…`, ...) son ignorados silenciosamente, ya que no hay
Regla de ejecución para anclarlos.

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

Esto excluye **todo** plugin mientras una ventana titulada como "0 A.D."
se centra, excepto `game/0ad` (excepción negativa) — es decir, una
permitlista de exactamente un plugin, expresado como "excluir todo,
entonces vuelve a aceptar uno."

### Una declaración es suficiente para un árbol de plugin entero

El patrón de destino se combina con la jerárquica de cada archivo de reglas
clave (su ruta de carpeta bajo `plugins/`), por lo que un comodín como
`game/0ad*` ya cubre cada archivo de reglas en ese subárbol. El
declaración sólo necesita aparecer en ** un archivo** del plugin (para
ejemplo su archivo `start`) — no necesita ser repetido en cada
archivo de reglas.

## Behavior

- Comprobado en cada llamada `process_text_in_background` (voz o
  entrada terminal por igual), comparando el título de ventana actual
  contra todas las declaraciones recogidas.
- Activa inmediatamente: ya que la ventana ya está confirmada
  tiempo de detección, no hay periodo de lanzamiento (a diferencia de un
  exclusión `while_window`, que obtiene una corta gracia
  período para cubrir la brecha entre la emisión de un comando de lanzamiento y el
  ventana en realidad aparece).
- Desactiva automáticamente una vez que la ventana se deja, a través de la
  misma lógica de poda que maneja `while_window`
  exclusiones.

# Verificarlo despedido

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

Una línea como la siguiente confirma la activación:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

## Relación con `exclude_rules`

`exclude_rules` (una opción de regla) y estos dos atributos comparten el
mismo motor de exclusión subyacente (`ACTIVE_RULE_EXCLUSIONS`,
Alcance `while_window`, podado en cambio de ventana). La diferencia es
sólo *cómo* una exclusión se arma: por una regla disparada, o por ventana
Centrarse solo. Ambos pueden ser activos para el mismo plugin en el mismo
tiempo sin conflicto.
