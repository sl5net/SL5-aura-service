> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

(docs/CreatingNewPluginModules.md) ﺓﺪﻳﺪﺟ ﺔﻴﻓﺎﺿﺇ ﺕﺍﺪﺣﻭ ءﺎﺸﻧﺇ ##

.ﺎﻬﺗﺭﺍﺩﺇﻭ ﺎﻬﺘﻠﻜﻴﻫﻭ ﻚﺑ ﺔﺻﺎﺨﻟﺍ ﺔﺼﺼﺨﻤﻟﺍ ﺕﺍﺪﺣﻮﻟﺍ ءﺎﺸﻧﺇ ﺔﻴﻔﻴﻛ ﻞﻴﻟﺪﻟﺍ

ﺕﺍﺪﻠﺠﻤﻟﺍ ﻰﻟﺇ ﺓﺪﻨﺘﺴﻤﻟﺍ ﺕﺍﺪﺣﻮﻟﺍ :ﻲﺳﺎﺳﻷ﻿ﺍ ﻡﻮﻬﻔﻤﻟﺍ ###

.ﻞﻴﻤﺤﺘﻠﻟ ﺔﻠﺑﺎﻗ ﺔﻴﻄﻤﻧ ﺓﺪﺣﻮﻛ ﻲﻋﺮﻓ ﺪﻠﺠﻣ ﻞﻛ ﻞﻣﺎﻌﻳﻭ ﻞﻴﻟﺪﻟﺍ ﺍﺬﻫ ﺢﺴﻤﺑ ﺎ

دليل الخطوة خطوة إلى الأمام لإنشاء وحدة

> ** Qick Tip (`Ctrl+N` in Interactive Rule search):** On Linux, you can press `Ctrl+N` in `run_rule.sh` / `search_rules.sh` to auto-generate a window-scoped blueprint rule from your current prompt under `config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py` (including `__init__.py` files, `_common_meta`, and `# EXAMPLE:`) and open it directly in your editor. انظر [Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-arlang.md).

اتبع هذه الخطوات لخلق نموذج جديد، على سبيل المثال، لحمل المكروات في لعبة محددة.

** نفايغيت إلى دليل الخرائط **
   وتقيم جميع وحدات القواعد في ملف المشروع `config/maps/`.

♪ ♪ ♪
   اصنع ملف جديد The name should be descriptive and use underscores instead of spaces (e.g., `my_game_macros`, `custom_home_automation`).

إضافة مجلدات فرعية للغة (خطوة حاسمة)**
   داخل ملفك الجديد يجب أن تخلق ملفات فرعية لكل لغة تنوي دعمها

   *   ** الاتفاقية:** وتكون أسماء هذه الملفات الفرعية ** رموزاً لغوية صالحة**. ويستخدم النظام هذه الأسماء لتحميل القواعد الصحيحة للغة النشطة.
   *   ** أمثلة متصوَّرة:** `de-DE`, `en-US`, `en-GB`, `pt-BR`
   *   ** وإذا استخدمتم اسما غير عادي مثل `german` أو `english_rules`، فإن النظام إما أن يتجاهل الملف أو يعامله كوحدة مستقلة غير لغوية.

أضف ملفات قواعدك
   ضعي ملفات قواعدكِ (مثلاً، `FUZZY_MAP_pre.py`) داخل الملف الفرعي للغة المناسبة. وأسهل طريقة للبدء هي نسخ محتويات ملف نموذجي للغة قائم لاستخدامه كنموذج.

## هيكل الدليل المثالي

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

إدارة الطرائق في الاتحاد

ويهدف هذا النظام إلى الحد الأدنى من التشكيل.

Modules (The Default)

Modules are **enabled by default** وطالما يوجد ملف للوحدة في `config/maps/`، فإن النظام سيجدها ويضع قواعدها. ** أنت لا تحتاج إلى إضافة دخول إلى ملفك لإتاحة وحدة جديدة. ? ?

Disabling Modules

لتعطيل وحدة، يجب أن تضيف مدخلاً لها في القاموس `PLUGINS_ENABLED`

(Optional) For True/False, you can also use 1/0. غير أن هذا غير شائع ويمكن أن يقلل من إمكانية القراءة.

** مثال (`config/settings.py`):*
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
مذكرات التصميم الهامة

*   ** مؤسسة &quot; Behavior: No Entry Equals `True`*
    وإذا لم تدرج وحدة في قائمة القاموس `PLUGINS_ENABLED`، فإنها تعتبر** تفاعلية** عن طريق التقصير. هذا التصميم يبقي ملف التكوين نظيفاً، لأنّك بحاجة فقط لقائمة الاستثناءات.

*   مُختصرة في التمكين
    نظام تشكيلك يفهم أيضاً أن إدراج مفتاح الوحدة بدون قيمة يعني أنه مُمكّن وعلى سبيل المثال، فإن إضافة `"wannweil"` إلى القاموس هي نفس إضافة `"wannweil": True`. وهذا يوفر نقصاً ملائماً للوحدات التمكينية.
    
    (Optional) For True/False, you can also use 1/0. غير أن هذا غير شائع ويمكن أن يقلل من إمكانية القراءة.

*   ** نُظُم الوالدان:** السلوك المقصود هو أن تعطل وحدة الوالدين          
    :: تعطيل جميع وحداتها الخاصة بالأطفال وملفات اللغات الفرعية آليا. على سبيل المثال، وضع `"standard_actions": False` يجب أن يمنع كلا من `de-DE` و `en-US` من التحميل. (27.10.'25 Mon)
    
*   **
    والهدف هو زيادة تعزيز هذا النظام. For example, providing a way for child module settings to be respected even if the parent is disabled, or introducing more complex inheritance rules. (27.10.'25 Mon)


    
    
    
&apos; ١ &apos; من الأنسب، في الواقع، تسليط الضوء على المراقبة عن طريق أوامر الصوت مباشرة في قسم الوثائق هذا ]١[.

&apos; ٢ &apos; نوسع نطاق المشروع مع وصف واضح لأوامر التحكم الرئيسية أو الصوتية )مثل &quot; أورا &quot; ، وننتقل إلى أسلوب التعلّم &quot; (، ونشرح بإيجاز كيف أن &quot; `toggle_learning.py` &quot; تؤتمت مع حيوانات الخروج والدخل ]٢[.


التمكين من أسلوب التعلم (التدريب غير المتوائم)

لتسمح لوحدتك العرفية أن تتعلم تلقائياً عبارات غير معترف بها عندما تكون "الطريقة التعلمية" نشطة، يمكنك أن تذيع قاعدة للصيد في القاع**

هذه القاعدة تحتج ببطولة التدريب الغير متطابقة عندما لا توجد قاعدة محددة أخرى في ملفك

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

ويستخدم البلوغ التدريبي `f'{str(__file__)}'` لتحديد موقع ملفك وتذييل العبارة غير المعترف بها تلقائيا إلى المجموعة الأولى من القواعد (مثل مجموعة القيادة الرئيسية).

مهاجمة طريق التعلم عبر قيادة الصوت

وبدلاً من تحرير الملفات يدوياً، فإن الطريقة الأكثر راحة لإدارة هذه الميزة هي من خلال أوامر صوتية مبنية:

*   ** To Enable:** Say * "Aura, learning mode on"* or *"Aura, start learning mode"*.
*   ** To Disable:** Say *Aura, learning mode off* or *Aura, stop learning mode*.

هذه الأوامر تُطلق (سينلينيكودياكس) خلف المشاهد، التي تُعلّق تلقائياً أو لا تُضمّن جميع الخطوط عبر ملفات الخرائط النشطة.
    
    
    
    
Tip: After defining your regex patterns, run `python3 tools/map_tagger.py` to automatically generate searchable examples for the CLI tools. انظر [Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-arlang.md) للتفاصيل. *

