> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

ऑरा SL5 हुक्स: जोड़ा गया

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'on_file_load'
HOOK_RELOAD = 'on_reload'
HOOK_UPSTREAM = 'on_folder_change'
HOOK_TICK = 'on_tick'

on_folder_change() और
हॉट-रीलोड के बाद तर्क को ट्रिगर करने के लिए on_reload()। जटिल पैकेजों के लिए सुरक्षित_पैकर.py जैसी मूल स्क्रिप्ट में "डेज़ी चेन" निष्पादन के लिए इसका उपयोग करें।

# डेवलपर गाइड: प्लगइन लाइफसाइकिल हुक

ऑरा SL5 प्लगइन्स (मैप्स) को विशिष्ट "हुक" को परिभाषित करने की अनुमति देता है जो मॉड्यूल की स्थिति बदलने पर स्वचालित रूप से निष्पादित होते हैं। यह **सुरक्षित निजी मानचित्र** प्रणाली जैसे उन्नत वर्कफ़्लो के लिए आवश्यक है।

## `on_folder_change` हुक हुक

`on_folder_change` हुक डिटेक्शन कार्यान्वित किया गया। पुनः लोडर अब निर्देशिका को स्कैन करता है

## `on_reload()` हुक

`on_reload()` फ़ंक्शन एक वैकल्पिक फ़ंक्शन है जिसे आप किसी भी मैप मॉड्यूल में परिभाषित कर सकते हैं।

### व्यवहार
*   **ट्रिगर:** किसी मॉड्यूल के सफलतापूर्वक **हॉट-रीलोड** (फ़ाइल संशोधन + वॉयस ट्रिगर) के तुरंत बाद निष्पादित किया जाता है।
*   **संदर्भ:** मुख्य एप्लिकेशन थ्रेड के भीतर चलता है।
*   **सुरक्षा:** `try/except` ब्लॉक में लपेटा गया। यहां त्रुटियां लॉग की जाएंगी लेकिन एप्लिकेशन **क्रैश नहीं** होगी।

### उपयोग पैटर्न: "डेज़ी चेन"
जटिल पैकेजों (जैसे निजी मानचित्र) के लिए, आपके पास अक्सर कई उप-फ़ाइलें होती हैं, लेकिन केवल एक केंद्रीय स्क्रिप्ट (`secure_packer.py`) को तर्क को संभालना चाहिए।

आप कार्य को ऊपर की ओर सौंपने के लिए हुक का उपयोग कर सकते हैं:

```python
# Example: Delegating logic to a parent script
import importlib.util
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def on_reload():
    """
    Searches for 'secure_packer.py' in parent directories and executes it.
    """
    logger.info("🔄 Map modified. Triggering packer...")
    
    current_path = Path(__file__).resolve()
    search_dir = current_path.parent
    packer_script = None

    # Search upwards (max 4 levels)
    for _ in range(4):
        candidate = search_dir / "secure_packer.py"
        if candidate.exists():
            packer_script = candidate
            break
        if search_dir.name in ["maps", "config"]: break
        search_dir = search_dir.parent

    if packer_script:
        try:
            # Dynamic Import & Execution
            spec = importlib.util.spec_from_file_location("packer_dyn", packer_script)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            if hasattr(module, 'on_reload'):
                module.on_reload()
        except Exception as e:
            logger.error(f"❌ Failed to run packer: {e}")
```

## स्टार्टअप हुक: `on_plugin_load()` और `on_file_load()`

*   **ट्रिगर:** `load_maps_for_language()` के दौरान ऑरा प्रक्रिया के अनुसार एक बार निष्पादित (`state_manager.py` में PID लॉक फ़ाइल द्वारा संरक्षित)।
*   **स्वचालित स्टार्टअप:** चूंकि `main.py` मॉडल लोड होने के ठीक बाद प्रारंभिक `'Program loaded'` पास ट्रिगर करता है, `on_plugin_load()` ऑरा स्टार्टअप पर स्वचालित रूप से चलता है।

## आवधिक हुक: `on_tick()`

*   **ट्रिगर:** `run_tick_hooks()` के माध्यम से `scripts/py/func/main.py` में मुख्य लूप से समय-समय पर (~5-सेकंड अंतराल) कॉल किया जाता है।
*   **उपयोग के मामले:** अलार्म, टाइमर, अनुस्मारक, या हल्के आवधिक स्थिति जांच।
*   **सुरक्षा एवं जीवनचक्र:**
    *   `try/except` में लपेटा गया है ताकि प्लगइन त्रुटियां कभी भी ट्रिगर प्रोसेसिंग को बाधित न करें।
    *   स्व-परीक्षण (`AURA_SELF_TEST_RUNNING=1` या `core_logic_self_test_FILE_is_running`) के दौरान स्वचालित रूप से छोड़ दिया गया।
    *   `PLUGINS_ENABLED`, `RULES_EXCLUDE` और `map_reloader.py` के माध्यम से हॉट-रीलोड का सम्मान करता है।
    *   **महत्वपूर्ण:** `on_tick()` को तेज़ और अवरोध रहित रखें; यदि कोई ऑपरेशन अवरुद्ध हो सकता है तो पृष्ठभूमि थ्रेड उत्पन्न करें।

## प्लगइन दृढ़ता और क्रॉस-प्लेटफ़ॉर्म टीटीएस

*   **डेटा संग्रहण:** लगातार प्लगइन स्थिति को `data/<plugin_name>/` के अंतर्गत संग्रहीत करें (`get_aura_project_root()` के माध्यम से हल किया गया)।
*   **स्पोकन आउटपुट (टीटीएस):** `scripts/py/func/audio_manager.py` से `speak_inclusive_fallback(text_to_speak, language_code)` का उपयोग करें (Linux `espeak`/`espeak-ng`, Windows PowerShell SAPI और macOS `say` को एसिंक्रोनस रूप से सपोर्ट करता है)।
