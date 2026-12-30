> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

ﺙﺩﺍﻮﺤﻟﺍ ﺕﺎﻄﻘﻟﻭ ﺐﻠﻘﻟﺍ ﺕﺎﻀﺒﻧ ﺐﻗﺍﺮﻣ #

ﺔﻳﺎﻏ ##

.ﺎﻘًﺣﻻ﻿ ﺎﻬﻠﻴﻠﺤﺘﻟ ﺎﻴًﺋﺎﻘﻠﺗ ﺔﻴﺼﻴﺨﺸﺘﻟﺍ ﺕﺎﻣﻮﻠﻌﻤﻟﺍ ﻆﻔﺤﻳﻭ ﺔﺑﺎﺠﺘﺳﻻ﻿ﺍ ﻦﻋ ﺔﻴﺴ

# كيف يعمل القلب #

- يكتب `aura_engine.py` &quot; Unix timestamp to `/tmp/sl5_aura/aura_engine.heartbeat` &quot; كل ٥ ثوان )حلقة رئيسية في `scripts/py/func/main.py`(
- ويقرأ أيضاً ملف البداية (`scripts/activate-venv_and_run-server.sh`) ليقرر ما إذا كانت هناك حاجة إلى إعادة

# Watchdog Script

- الموقع: `scripts/monitoring/heartbeat/watchdog_check.sh`
- يركض كل دقيقة عبر "كرون"
- يقارن الوقت الحالي بأوقات القلب
- الحد الأدنى: 30 ثانية (6x فترة الكتابة العادية)
- تتعقب الدولة في `scripts/monitoring/state/heartbeat_status` (`ok` أو `stale`) لإثارة طلق ناري فقط على الموافقة على الانتقال الثابت، وليس على كل شيق ثابت

# Snapshot Contents

وفيما يتعلق بالانتقال إلى مرحلة البيع، تُكتب شركة `scripts/monitoring/snapshot/collect_snapshot.sh` ملفا زمنيا إلى شركة `incidents/`:

- حالة العملية (`pgrep -af`)
- آخر 200 خط من طراز `log/aura_engine.log`
- Memory (`free -h`) and disk (`df -h`)
- ذيل من طراز `dmesg` (ربما تفشل مع خطأ في الأذن تبعاً لثقة النظام)
- `uptime`

التناوب

`scripts/monitoring/snapshot/rotate_snapshots.sh` يحتفظ بأحدث 10 طلقات، يزيل كبار السن.

? Adjusting the Threshold

Edit `STALE_THRESHOLD_SECONDS` in `scripts/monitoring/heartbeat/watchdog_check.sh`.

الحد المعروف

وقد يتطلب `dmesg` الحصول على إذن مرتفع في بعض النظم. إن كان الأمر كذلك، فإن قسم دقّة الطلقات يُظهر خطأ في الأذن بدلاً من إنتاج لوجّات العجلات.

ما يتصل بذلك

`docs/TROUBLESHOOTING.md` لديه الخطوات المؤثرة للمستعملين من أجل ضربة قلب ثابتة.
