> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# دفتر مراجعة AURA

قم بمراجعة المخزن المؤقت لفحص اقتراحات LanguageTool وتطبيقها قبل إدخال النص الذي تم إملاؤه في النافذة المستهدفة.

## الضوابط والاختصارات

مواد قصيرة (دورة `Tab`)
Press `Tab` (when suggestions are visible) or force the `[Tab: ...]` blue to cycle modes:
- **Direct** (`[Tab: 0-9]`): press `0`-`9` directly.
- ** Alt** (`[Tab: Alt+0-9]`): press `Alt+0`-`Alt+9` (`Option` on macOS).
- ** NumPad** (`[Tab: NumPad]`): press NumPad digits `0`-`9`.

ولا يزال تفضيل &quot; سينلينكوديخ &quot; (`shortcut_mode`) و &quot; `enter_submits` &quot; (`data/_scratchpad/state.json`).

مفاتيح الإجراء المقترح
- **`1`-`8`**: Apply the corresponding LanguageTool suggestion blue (also readable by mouse; blues wrap automatically across multiple rows).
- **`9` (`All`)**: تطبيق البديل الأول لكل مباراة يظهر في الصف الأعلى بجانب الزر التلميح فقط عندما يوجد أكثر من مباراة واحدة قابلة للاستبدال
- **`0` (`All & Inject`)**: تطبيق الاستبدال الأول لكل مباراة، النص بالحقن، وإغلاق. وعندما لا توجد تطابقات، يُظهر رئيسها `Alt+0: Inject` في نمط `alt` أو `Inject & Close` في أشكال أخرى.
- ** `Enter` / `Ctrl+Enter` (`Cmd+Enter` on macOS)**: Inject and close (click the top-left hint blue toggle whether `Enter` submit or inserts a newline).
- ** `Esc` / `Discard`**: اغلق الباب بدون حقن

# Routing &quot; Rule Behavior
- **Settings**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, active even when `DEV_MODE = 1`; bypassed during `AURA_SELF_TEST_RUNNING`) and `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` | `"async"` | `"skip"`).

- ** E`FUZZY_MAP_pre` تطابق كامل**: Bypasses Scratchpad and injects directly (useful for commands and form fields).
- ** خطاب غير رسمي: `FUZZY_MAP`**: يفتح أو يذيع لـ(سكراتشباد) عندما يُمكن استعراض (مود).
- ** CLI / API (`output_dir_override`)**: وتطلب شركة `/process_cli` التجاوز عن طريق شركة Scratchpad وكتابة ملفات النواتج مباشرة.

? Cross-Platform Notes
- ** مفاتيح موديل** (`scripts/py/func/scratchpad/modifier_state.py`): متعهدو شركة `is_ctrl_pressed` وشركة `is_alt_pressed` للمساعدة خريطة `Control` و`Alt` لكل منصة (Linux `Mod1` Alt, Windows `0x20000` Alt while ignoring NumLock `0x0008`, macOS `0x0008` Command as Ctrl and `0x0010` Option as Alt.
- ** لون بوتون** (`scripts/py/func/scratchpad/create_action_button.py`): يبقي `tk.Button` دون تغيير على لينكس/ويندوز، ويستخدم نقرا/شديدا `tk.Label` على ماكاسوس بحيث تظل الألوان المظلمة عادة قابلة للقراءة تحت أكوا تيك.
- ** EUI fonts** (`scripts/py/func/scratchpad/ui_font.py`): Pure `resolve_ui_font_family` and `get_ui_font` helpers return `"Sans"` on Linux, `"Segoe UI"` on Windows, and `"Helvetica"` on macOS.
- ويتم فصل مسارات شفرات ماكوس وويندوز عن طريق البارامترات الصريحة `platform` لاختبار الوحدة، ولم يجر اختبارها بعد على نظم التشغيل تلك.

الحديات المعروفة
- ** يصدر الكلور إيموجي عن لينكس/X11**: Tcl/Tk `8.6.16` on X11 has limited color emoji rendering inside `tkinter.Text`, depending on fontconfig fallback. ولا تزال الشخصيات غير الـ BMP UTF-8 (مثل `U+1F5E3`) تُحفظ داخليا وتُحقن حقنا في النافذة المستهدفة.

