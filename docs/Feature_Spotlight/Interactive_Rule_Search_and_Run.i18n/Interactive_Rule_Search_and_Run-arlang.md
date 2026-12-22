> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

ﺎﻬﻠﻴﻐﺸﺗﻭ ﺪﻋﺍﻮﻘﻟﺍ ﻦﻋ ﻲﻠﻋﺎﻔﺘﻟﺍ ﺚﺤﺒﻟﺍ #

.ﻱﺭﻮﻔﻟﺍ ﺬﻴﻔﻨﺘﻟﺍﻭ ﺔﻴﺤﻟﺍ ﺔﺣﻼ﻿ﻤﻟﺍﻭ ﺔﻴﺗﻮﺼﻟﺍ ﺮﻣﺍﻭﻷ﻿ﺍ ﻦﻴﺑ ﻂﺑﺍﺮﻟﺍ ﻼً﻿ﻋﺎﺟ ،ﻲ

## الميزات الأساسية
[1] ** البحث المباشر ثنائي الجزء (`fzf`): ** يقوم الجزء الأيسر بتصفية ملفات القاعدة؛ يعرض الجزء الأيمن معاينة سياق السطر عبر `preview_rule.py`.
[2] ** عمليات التنفيذ الفورية (`Enter` / `Ctrl+R`): ** تشغيل أمر الهدف المستخرج على الفور عبر `run_palette_command.py` في الخلفية.
[3] ** التحرير المباشر (`Ctrl+E`): ** يقوم بتشغيل المحرر (CudaText مع `@line`، Kate/VS Code مع `--line`) مباشرة على السطر المستهدف.
[4] ** مفتاح التشغيل السريع للنافذة العائمة: ** مرتبط بـ `Super+S` للحصول على سير عمل سريع ومتكامل لمساحة العمل على سطح المكتب.
[5] **مدعم بالأوامر الصوتية:** تعمل العديد من الأوامر الصوتية على تكوين أنماط البحث مسبقًا في `search_rules.sh` لإجراء عمليات بحث سريعة ومستهدفة.
[6] ** إنشاء قاعدة المخطط (`Ctrl+N`): ** إنشاء قاعدة مخطط `FUZZY_MAP_pre.py` على نطاق النافذة أو إلحاقها (مع `__init__.py` و`_common_meta` و`only_in_windows` و`# EXAMPLE:`) من الموجه الحالي ضمن `config/maps/_privat/quick_rules/<app>/<lang>/` وفتحه في المحرر الخاص بك.
[7] **القواعد المثبتة بالسياق (`⭐[APP]`):** في `run_rule.sh`، يتم وضع علامة `⭐[APP]` على ما يصل إلى 3 قواعد `only_in_windows` للنافذة النشطة (يتم تحديد الأولوية حسب سجل التنفيذ الحديث) ويتم تثبيتها في الأعلى عندما يكون الاستعلام فارغًا.

ﺕﺎﺼﻨﻤﻟﺍ ﺩﺪﻌﺘﻣ ﻢﻋﺩ ##
- .(`Ctrl+X` / `Ctrl+A`) ﺔﻈﻓﺎﺤﻟﺍ ﺕﺎﻴﻠﻤﻋﻭ ﺦﻳﺭﺎﺘﻟﺍ ﻊﺒﺘﺗ ﻊﻣ
- .ﺔﻴﻓﺮﻄﻟﺍ ﻲﻓ ﺔﻔﻴﻔﺧ ﺚﺤﺑ ﺕﺎﻴﻧﺎﻜﻣﺇ ﻡﺪﻘﺗ ﺓﺪﻋﺎﺴﻣ ﺓﺍﺩﺃ **:(XINLINECODE4

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




