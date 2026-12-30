> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

## Problema: Aura deja de responder / Latidos cardíacos se apilan

*Síntoma* Aura estaba trabajando, luego se detuvo silenciosamente. Sin diálogo de fallo, sin error obvio.

**Ver la edad del latido del corazón:**
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
Un valor superior a 30 significa que el latido cardíaco está estancado (Aura probablemente colgado o muerto).

**Comprobar si el proceso sigue funcionando:**
```bash
pgrep -af aura_engine.py
```

** instantáneas de incidentes automáticos:**

Un vigilante revisa el latido del corazón cada minuto a través del cron. Cuando se mantiene firme, se guarda una instantánea automáticamente a `incidents/` (la cola de registro, estado de proceso, memoria, disco, tiempo de trabajo), manteniendo los últimos 10 incidentes.
```bash
ls -la incidents/
```

**Reiniciar si no funciona:**
```bash
scripts/restart_venv_and_run-server.sh
```

Fuente: `scripts/monitoring/heartbeat/watchdog_check.sh`


# Troubleshooting SL5 Aura

Diagnóstico rápido

Siempre empieza aquí:

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

## Problema: Aura no comienza

*Síntoma* Sin sonido de arranque, sin proceso visible en `pgrep`.

# Comprobar el registro #
```bash
tail -30 log/aura_engine.log
```

**Causas comunes**

vulnerable error en el registro Silencio
|---|---|
Silencio `ModuleNotFoundError` Silencio Correr script de nuevo: `bash setup/manjaro_arch_setup.sh`
Se ha recreado `No module named 'objgraph'` ← `.venv` — reinstalación: `pip install -r scripts/infra/requirements/requirements.txt`
Silencio `Address already in use` TENIDO Matar el viejo proceso: `pkill -9 -f aura_engine`
Silencio `Model not found` Silencio Re-run setup para descargar modelos desaparecidos
Silencio `pygame.mixer not available`  See "No Sound on Startup" below  tolera

---

## Problema: No Sound on Startup (pygame.mixer)

*Síntoma* Advertencia o error sobre `pygame.mixer` no disponible. Aura comienza
pero no suena.

*Causa* La construcción de pygame de su sistema no incluye soporte de audio, o SDL2
Faltan bibliotecas de audio.

**Fix on Arch/Manjaro:**
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

**Fix on Ubuntu/Debian:**
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

Aura seguirá trabajando sin sonido, esto no es un error fatal.

---

## Problema: Aura se agita después de la primera dictadura

*Síntoma* Funciona una vez, luego muere silenciosamente.

# Comprobando estoderr #
```bash
cat /tmp/aura_stderr.log | tail -30
```

**Si ves `Segmentation Fault` o `double free`:**

Este es un problema conocido en sistemas con glibc 2.43+ (CachyOS, nuevo Arco).

```bash
sudo pacman -S mimalloc
```

mimalloc es utilizado automáticamente por el script de inicio si se instala. Confirme que es activo – debe ver esto en el inicio:
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

## Problema: La clave del desencadenante no hace nada

*Síntoma* Presiona el hotkey pero no pasa nada — ningún sonido, ningún texto.

**Comprobar si el reloj de archivo está corriendo:**
```bash
pgrep -a type_watcher
```

Si no aparece nada, reiniciar Aura:
```bash
./scripts/restart_venv_and_run-server.sh
```

**Comprobar si el archivo de gatillo está siendo creado:**
```bash
ls -la /tmp/sl5_record.trigger
```

Si el archivo nunca se crea, su hotkey no está funcionando — ver a continuación.

---

## Problema: Hotkey Not Working on Wayland

**Síntoma:** El CopyQ está instalado y configurado, pero pulsando el hotkey sí
nada en una sesión de Wayland.

**Causa:** Los hotkeys mundiales de CopyQ no funcionan fiablemente en Wayland sin
configuración adicional. Esto afecta a KDE Plasma, GNOME y otros
Los compositores de Wayland.

### Option 1: KDE System Settings (Recomendado para KDE Plasma)

1. Abrir **System Settings → Atajos → Atajos personalizados**
2. Crear un nuevo atajo de tipo **Command/URL**
3. Establecer el comando para:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. Asignar su combinación clave preferida (por ejemplo, `F9` o `Ctrl+Alt+Space`)

### Option 2: dotool (Works on any Wayland compositor)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

A continuación, utilice el gestor de acceso directo del escritorio para ejecutar:
```bash
touch /tmp/sl5_record.trigger
```

## Opción 3: ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

A continuación, configure su acceso directo para ejecutar:
```bash
touch /tmp/sl5_record.trigger
```

## Opción 4: GNOME (utilizando dconf / Ajustes GNOME)

1. Abrir **Configuración → Teclado → Atajos personalizados**
2. Añadir un nuevo atajo con comando:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. Asignar una combinación clave

## Option 5: CopyQ with Wayland fix

Algunos compositores Wayland permiten que CopyQ funcione si se inicia con:
```bash
QT_QPA_PLATFORM=xcb copyq
```

Esto obliga a CopyQ a usar XWayland, que soporta los hotkeys globales.

---

## Problema: El texto aparece pero sin correcciones

*Síntoma* La dictadora funciona pero todo permanece bajo, sin correcciones de gramática.

**Comprobar si LanguageTool está corriendo:**
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

Si esto devuelve un error, LanguageTool no está funcionando. Aura debería empezar
automáticamente — compruebe el registro de errores relacionados con LanguageTool:

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

**Check LanguageTool log:**
```bash
cat log/languagetool_server.log | tail -20
```

---

## Problema: Aura Colga en DEV MODE

*Síntoma* Con `DEV_MODE = 1`, Aura cuelga después del primer gatillo y se detiene
respondiendo.

*Causa* El alto volumen de registro de múltiples hilos sobrecarga el sistema de registro.

**Fix:** Añadir un filtro de registro en `config/filters/settings_local_log_filter.py`:

```python
LOG_ONLY = [
    r"Successfully",
    r"CRITICAL",
    r"📢📢📢 #",
    r"window_title",
    r":st:",
]
LOG_EXCLUDE = []
```

Guardar el archivo — Aura recarga el filtro automáticamente. No es necesario reiniciar.

---

## Problema: plugins.zip Crece sin fin / alta CPU

**Síntoma:** 100% CPU, ventiladores a toda velocidad, `plugins.zip` crece sin parar.

*Causa* El empaquetador seguro está reenvasando archivos en un bucle infinito.

**Fix:** Asegúrese de que los archivos `.blob` y `.zip` están excluidos del escaneo de tiempo.
Compruebe `scripts/py/func/secure_packer_lib.py` alrededor de la línea 86:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

Si falta esta línea, agréguela.

---

## Problema: Reglas que no se ajustan

*Síntoma* Usted dicta una frase disparador pero la regla no hace nada.

* Lista de verificación*

1. ¿La regla está en el archivo correcto? (`FUZZY_MAP_pre.py` = antes de LanguageTool,
   `FUZZY_MAP.py` = después)
2. ¿Se guarda el archivo del mapa? Aura vuelve a cargar ahorre — comprobar el registro para
   `Successfully reloaded`.
3. ¿El patrón coincide con lo que realmente se transcribe Vosk? Compruebe el registro para
   la transcripción cruda:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. ¿Está activada `only_in_windows` y la ventana equivocada?
5. ¿Una regla más general coincide primero? Las reglas se procesan de arriba a abajo —
   poner reglas específicas ante las generales.

---

## Collecting Logs for Bug Reports

Al informar de un problema, por favor incluya:

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

Entrada a: [GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
