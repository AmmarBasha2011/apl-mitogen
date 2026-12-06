# مكتبة mitogen للغة APL

مكتبة ansible_mitogen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ansible_mitogen`.

## التثبيت

```
عمار مكتبة تحميل mitogen
```

أو من داخل مشروعك:

```apl
استورد ansible_mitogen
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ansible_mitogen`، فلازم تكون متسطبة:

```
pip install mitogen
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 29، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انسيبل_ميتوجين_افينيتي_بوليسي` | `ansible_mitogen.affinity.Policy` | دالة |
| `انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_سوبروسيس` | `ansible_mitogen.affinity.Policy.assign_subprocess` | دالة |
| `انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_كونترولير` | `ansible_mitogen.affinity.Policy.assign_controller` | دالة |
| `انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_موكسبروسيس` | `ansible_mitogen.affinity.Policy.assign_muxprocess` | دالة |
| `انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_وركير` | `ansible_mitogen.affinity.Policy.assign_worker` | دالة |
| `انسيبل_ميتوجين_افينيتي_ثابت_بوليسي` | `ansible_mitogen.affinity.FixedPolicy` | دالة |
| `انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_سوبروسيس` | `ansible_mitogen.affinity.FixedPolicy.assign_subprocess` | دالة |
| `انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_كونترولير` | `ansible_mitogen.affinity.FixedPolicy.assign_controller` | دالة |
| `انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_موكسبروسيس` | `ansible_mitogen.affinity.FixedPolicy.assign_muxprocess` | دالة |
| `انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_وركير` | `ansible_mitogen.affinity.FixedPolicy.assign_worker` | دالة |
| `انسيبل_ميتوجين_افينيتي_حالة` | `ansible_mitogen.affinity.State` | دالة |
| `انسيبل_ميتوجين_افينيتي_سيم_ت` | `ansible_mitogen.affinity.sem_t` | دالة |
| `انسيبل_ميتوجين_افينيتي_سيم_ت_اكوير` | `ansible_mitogen.affinity.sem_t.acquire` | دالة |
| `انسيبل_ميتوجين_افينيتي_سيم_ت_ريليس` | `ansible_mitogen.affinity.sem_t.release` | دالة |
| `انسيبل_ميتوجين_افينيتي_سيم_ت_ينيت` | `ansible_mitogen.affinity.sem_t.init` | دالة |
| `انسيبل_ميتوجين_افينيتي_لينوكس_بوليسي` | `ansible_mitogen.affinity.LinuxPolicy` | دالة |
| `انسيبل_ميتوجين_بارسينج_بارس_سكريبت_ينتيربريتير` | `ansible_mitogen.parsing.parse_script_interpreter` | دالة |
| `انسيبل_ميتوجين_بارسينج_بارس_هاشبانج` | `ansible_mitogen.parsing.parse_hashbang` | دالة |
| `انسيبل_ميتوجين_كومبات_سيكس_ريريس` | `ansible_mitogen.compat.six.reraise` | دالة |
| `انسيبل_ميتوجين_كومبات_سيكس_ويث_ميتاكلاس` | `ansible_mitogen.compat.six.with_metaclass` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_جد` | `ansible_mitogen.module_finder.find` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_جد_ريلاتيف` | `ansible_mitogen.module_finder.find_relative` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_جلب_فولنام` | `ansible_mitogen.module_finder.get_fullname` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_جلب_كود` | `ansible_mitogen.module_finder.get_code` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_سكان` | `ansible_mitogen.module_finder.scan` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_سكان_فرومليست` | `ansible_mitogen.module_finder.scan_fromlist` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_مودول` | `ansible_mitogen.module_finder.Module` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_هل_بكج` | `ansible_mitogen.module_finder.is_pkg` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_والك_يمبورتس` | `ansible_mitogen.module_finder.walk_imports` | دالة |
| `انسيبل_ميتوجين_مودول_فيندير_بريفيكس` | `ansible_mitogen.module_finder.PREFIX` | ثابت |
