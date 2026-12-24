> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technical_Guide.md).*

# 🧠 SL5 Aura: Advanced Offline LLM Integration

**Status:** Producción lista
**Engine:** Ollama (Llama 3.2 3B)
**Latency:** Instant (traducido 0.1s en Cache Hit) / ~20s (Generación en CPU)

## 1. The "Architect & Intern" Philosophy
Aura opera en un modelo híbrido para equilibrar **precisión** y **flexibilidad**:
*   **El Arquitecto (RegEx/Python):** Ejecución puntual e instantánea para comandos del sistema (por ejemplo, "Open Browser", "Volume Up").
*   **El Intern (Local LLM):** Manijas consultas borrosas, sumamarización y conocimiento general. Sólo se activa si no se utilizan partidos de reglas estrictas o palabras clave específicas.

---

## 2. Performance Architecture

Para hacer un LLM local utilizable en las CPU estándar sin aceleración de GPU, implementamos una estrategia de rendimiento **3 capas**:

### Layer 1: The "Instant Mode" (Keywords)
*   **Trigger:** Palabras como "Instant", "Schnell", "Sofort".
*   **Logic:** Paga completamente el LLM. Compara las palabras clave de entrada de usuario contra la base de datos local SQLite usando la intersección de conjuntos.
*   **Latencia:** ** 0,05**

### Layer 2: The Smart Cache (SQLite)
*   **Logic:** Cada impulso es aplastado (SHA256). Antes de preguntar a Ollama, revisamos `llm_cache.db`.
*   **Característica " Variación activa":** Incluso si existe un golpe de caché, el sistema a veces (20% de probabilidad) genera una variante *nueva* para aprender diferentes frases para la misma pregunta. Idealmente, almacenamos ~5 variantes por pregunta.
*   **Característica "Adoración Semántica":** Para preguntas largas (conej.: 50 chars), utilizamos el LLM para extraer palabras clave primero (por ejemplo, "guía de instalación") y apretarlas en lugar de la frase completa. Esto coincide con "¿Cómo puedo instalar?" con "Instrucciones de instalación por favor".
*   **Latency: ** **~0.1s**

### Layer 3: The API Generation (Fallback)
*   **Logic:** Si no existe ningún caché, llamamos la API de Ollama (`http://localhost:11434/api/generate`).
*   **Optimización**
    *   ** Límites de riesgo:** `num_predict=150` (`AURA_TECH_PROFILE`) o `512` (`AURA_NORMAL_PROFILE` / modo lento) limita la longitud de respuesta.
    *   **Pintura de entrada:** Los textos grandes (README) se pasan a través de STDIN para evitar los límites del argumento OS.
*   **Latency:** **~15-25s** (CPU dependiente)

---

## 3. System Grounding (Anti-Hallucination)

Genéricos LLM tienden a inventar elementos GUI. `intent_router.py` utiliza **`AURA_NORMAL_PROFILE`** para consultas generales (`Computer`) e inyecciones **`AURA_TECH_PROFILE`** para consultas de Aura-dominio:

1.  **No GUI:** Aura es un servicio CLI sin cabeza.
2.  **No Config Files:** La lógica es el código Python, no `.json`/`.xml`.
3.  *Los trucos* El control externo funciona mediante la creación de archivos (`touch /tmp/sl5_record.trigger`), no APIs.
4.  **Instalación** Toma 10-20 minutos debido a descargas de modelos 4GB (prevenidos "Se instala en 3 segundos" mentiras).

---

## 4. The Clipboard Bridge (Linux Security)

Los servicios de fondo (sistemas) no pueden acceder directamente al portapapeles X11/Wayland debido al aislamiento de seguridad.
*   **Solución:** Un script de sesión de usuario (`clipboard_bridge.sh`) refleja el contenido del portapapeles a un archivo RAM-disk (`/tmp/aura_clipboard.txt`).
*   *Aura* Lea este archivo, pasando por todos los problemas de permiso.

---

## 5. Autoaprendizaje (Cache Warming)

Ofrecemos un script `warm_up_cache.py`.
1.  Lee el proyecto `README.md`.
2.  Hace que el LLM invente preguntas de usuario sobre el proyecto.
3.  simula estas preguntas contra Aura para pre-llenar la base de datos.
