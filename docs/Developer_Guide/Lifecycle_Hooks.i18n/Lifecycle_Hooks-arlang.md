> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

خطافات Aura SL5: تمت الإضافة

                                         HOOK_PLUGIN_LOAD = \'on_plugin_load'
                                             HOOK_FILE_LOAD = \'on_file_load'
                                                   HOOK_RELOAD = \'on_reload'
                                                                             
                                                       HOOK_TICK = \'on_tick'

                                                        on_folder_change() و
on_reload() لتشغيل المنطق بعد عمليات إعادة التحميل السريعة. استخدم هذا لتنفيذ "سلسلة ديزي" للبرامج النصية الأصلية مثل Secure_packer.py للحزم المعقدة.

# دليل المطور: خطافات دورة حياة البرنامج المساعد

يسمح Aura SL5 للمكونات الإضافية (الخرائط) بتعريف "خطافات" محددة يتم تنفيذها تلقائيًا عندما تتغير حالة الوحدة. يعد هذا أمرًا ضروريًا لسير العمل المتقدم مثل نظام **الخريطة الخاصة الآمنة**.

## الخطاف `on_folder_change` هوك

تم تنفيذ الكشف عن الخطاف `on_folder_change`. يقوم برنامج إعادة التحميل الآن بمسح الدليل

## خطاف `on_reload()`

تعد وظيفة `on_reload()` وظيفة اختيارية يمكنك تحديدها في أي وحدة خريطة.

### سلوك
*   **المشغل:** يتم تنفيذه مباشرة بعد نجاح الوحدة **إعادة التحميل السريع** (تعديل الملف + المشغل الصوتي).
*   **السياق:** يعمل ضمن سلسلة رسائل التطبيق الرئيسية.
*   **السلامة:** ملفوفة في كتلة `try/except`. سيتم تسجيل الأخطاء هنا ولكنها لن تؤدي إلى تعطل التطبيق.

### نمط الاستخدام: "سلسلة ديزي"
بالنسبة للحزم المعقدة (مثل الخرائط الخاصة)، غالبًا ما يكون لديك العديد من الملفات الفرعية، ولكن يجب أن يتعامل برنامج نصي مركزي واحد فقط (`secure_packer.py`) مع المنطق.

 يمكنك استخدام الخطاف لتفويض المهمة لأعلى:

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

## خطافات بدء التشغيل: `on_plugin_load()` و`on_file_load()`

*   **المشغل:** يتم تنفيذه مرة واحدة لكل عملية Aura أثناء `load_maps_for_language()` (محمي بواسطة ملف قفل PID في `state_manager.py`).
*   **بدء التشغيل التلقائي:** نظرًا لأن `main.py` يقوم بتشغيل تمرير `'Program loaded'` الأولي مباشرة بعد تحميل النماذج، فإن `on_plugin_load()` يعمل تلقائيًا عند بدء تشغيل Aura.

## الخطاف الدوري: `on_tick()`

*   **المشغل:** يتم الاتصال به بشكل دوري (فاصل زمني مدته 5 ثوانٍ تقريبًا) من الحلقة الرئيسية في `scripts/py/func/main.py` عبر `run_tick_hooks()`.
*   **حالات الاستخدام:** الإنذارات أو الموقتات أو التذكيرات أو فحوصات الحالة الدورية الخفيفة.
*                                     **السلامة ودورة الحياة:**
    *   تم تغليفه في `try/except` بحيث لا تؤدي أخطاء البرنامج المساعد أبدًا إلى مقاطعة معالجة المشغل.
    *   تم تخطيه تلقائيًا أثناء الاختبارات الذاتية (`AURA_SELF_TEST_RUNNING=1` أو `core_logic_self_test_FILE_is_running`).
    *   يحترم `PLUGINS_ENABLED` و`RULES_EXCLUDE` وعمليات إعادة التحميل الساخنة عبر `map_reloader.py`.
    *   **هام:** حافظ على `on_tick()` سريعًا وغير محظور؛ تفرخ سلسلة رسائل في الخلفية إذا كانت العملية قد يتم حظرها.

## استمرارية البرنامج المساعد وتحويل النص إلى كلام عبر الأنظمة الأساسية

*   ** تخزين البيانات: ** قم بتخزين حالة البرنامج المساعد الدائمة تحت `data/<plugin_name>/` (يتم حلها عبر `get_aura_project_root()`).
*   **الإخراج المنطوق (TTS):** استخدم `speak_inclusive_fallback(text_to_speak, language_code)` من `scripts/py/func/audio_manager.py` (يدعم Linux `espeak`/`espeak-ng` وWindows PowerShell SAPI وmacOS `say` بشكل غير متزامن).
