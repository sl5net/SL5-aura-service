> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technischer_Leitfaden.md).*

# 🧠 SL5 Aura: integración avanzada de LLM fuera de línea

**Estado:** Listo para producción
**Motor:** Ollama (Llama 3.2 3B)
**Latencia:** Instantánea (<0,1 s en el acceso al caché) / ~20 s (generación en la CPU)

## 1. La filosofía “Arquitecto & Pasante”
Aura utiliza un modelo híbrido para combinar **precisión** y **flexibilidad**:
*   **The Architect (RegEx/Python):** Ejecución determinista e inmediata para comandos del sistema ("abrir navegador", "subir volumen").
*   **El pasante (LLM local):** Maneja consultas confusas, resúmenes y conocimientos generales. Sólo se activa si no se aplica ninguna regla estricta.

---

## 2. Arquitectura de rendimiento

Para que un LLM local se pueda utilizar en CPU normales (sin GPU), nos basamos en una **estrategia de 3 pasos**:

### Etapa 1: El “Modo Instantáneo” (palabras clave)
*   **Activador:** Palabras como "Instantáneo", "Rápido", "Inmediato".
*   **Lógica:** Omite el LLM por completo. Compara las palabras clave de entrada directamente con la base de datos SQLite.
*   **Latencia:** **< 0,05 s**

### Nivel 2: La caché inteligente (SQLite)
*   **Lógica:** Cada mensaje tiene un hash (SHA256). El `llm_cache.db` se verifica antes de cada solicitud a Ollama.
*   **Función "Variación activa":** Incluso con un acierto de caché, el sistema a veces (20% de probabilidad) genera proactivamente una *nueva* variante de respuesta. Objetivo: ~5 variaciones por pregunta para mayor vivacidad.
*   **Función "Hashing semántico":** Para preguntas largas (>50 caracteres), el LLM primero extrae palabras clave (por ejemplo, "instrucciones de instalación") y las aplica un hash. Entonces "¿Cómo lo instalo?" y “Ayuda para la instalación, por favor” fueron reconocidos como idénticos.
*   **Latencia:** **~0,1 s**

### Etapa 3: generación de API (respaldo)
*   **Lógica:** Si no existe ningún caché, llamamos a la API de Ollama (`http://localhost:11434/api/generate`).
*   **Mejoramiento:**
    *   **Límites estrictos:** num_predict=150 (AURA_TECH_PROFILE) o 512 (AURA_NORMAL_PROFILE/modo lento) limita la longitud de la respuesta.
    *   **Tubería de entrada:** Los textos grandes (README) se pasan a través de STDIN para evitar los límites de argumentos del sistema operativo.
*   **Latencia:** **~15-25s** (dependiendo de la CPU)

---

## 3. Conexión a tierra del sistema (antialucinaciones)

Los LLM genéricos a menudo inventan GUI. intent_router.py usa AURA_NORMAL_PROFILE para solicitudes generales (computadoras) e inyecta AURA_TECH_PROFILE específicamente para el contexto de Aura:

1.  **Sin GUI:** Aura es un servicio CLI sin cabeza.
2.  **Sin archivos de configuración:** La lógica es código Python puro, sin `.json`/`.xml`.
3.  **Desencadenante:** El control externo se produce a través de eventos del sistema de archivos (`touch /tmp/sl5_record.trigger`), no a través de API.
4.  **Instalación:** Realmente toma entre 10 y 20 minutos debido a las descargas del modelo de 4 GB (evita falsas promesas).

---

## 4. El puente del portapapeles (seguridad de Linux)

Los servicios en segundo plano (systemd) a menudo no pueden acceder al portapapeles (X11/Wayland) por razones de seguridad.
*   **Solución:** Un script en la sesión del usuario (`clipboard_bridge.sh`) refleja el contenido en un archivo de disco RAM (`/tmp/aura_clipboard.txt`).
*   **Aura:** Lee este archivo y evita cualquier problema de permisos.

---

## 5. Autoaprendizaje (calentamiento de caché)

Usamos el script `warm_up_cache.py`:
1.  Lee el `README.md` del proyecto.
2.  Le asigna al LLM la tarea de plantear posibles preguntas de los usuarios.
3.  Le hace estas preguntas a Aura para completar automáticamente la base de datos.
