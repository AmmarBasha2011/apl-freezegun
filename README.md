Last updated: 2026-12-04

# مكتبة freezegun للغة APL

تجميد الوقت في الاختبارات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `freezegun`.

## التثبيت

```
عمار مكتبة تحميل freezegun
```

أو من داخل مشروعك:

```apl
استورد freezegun
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `freezegun`، فلازم تكون متسطبة:

```
pip install freezegun
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 44، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فريز_جن_إعداد_ريسيت_إعداد` | `freezegun.config.reset_config` | دالة |
| `فريز_جن_إعداد_سيتينجس` | `freezegun.config.Settings` | دالة |
| `فريز_جن_إعداد_كونفيجور` | `freezegun.config.configure` | دالة |
| `فريز_جن_إعداد_كونفيجوراتيون_خطأ` | `freezegun.config.ConfigurationError` | دالة |
| `فريز_جن_ابي_ادابت_تاريخ` | `freezegun.api.adapt_date` | دالة |
| `فريز_جن_ابي_ادابت_تاريخ_ووقت` | `freezegun.api.adapt_datetime` | دالة |
| `فريز_جن_ابي_بيكل_فاك_تاريخ` | `freezegun.api.pickle_fake_date` | دالة |
| `فريز_جن_ابي_بيكل_فاك_تاريخ_ووقت` | `freezegun.api.pickle_fake_datetime` | دالة |
| `فريز_جن_ابي_تاريخ_إلى_فاكيدات` | `freezegun.api.date_to_fakedate` | دالة |
| `فريز_جن_ابي_تاريخ_ووقت_إلى_فاكيداتيتيم` | `freezegun.api.datetime_to_fakedatetime` | دالة |
| `فريز_جن_ابي_تيكينج_تاريخ_وقت_فاكتوري` | `freezegun.api.TickingDateTimeFactory` | دالة |
| `فريز_جن_ابي_تيكينج_تاريخ_وقت_فاكتوري_تيك` | `freezegun.api.TickingDateTimeFactory.tick` | دالة |
| `فريز_جن_ابي_تيكينج_تاريخ_وقت_فاكتوري_موف_إلى` | `freezegun.api.TickingDateTimeFactory.move_to` | دالة |
| `فريز_جن_ابي_جلب_كورينت_وقت` | `freezegun.api.get_current_time` | دالة |
| `فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري` | `freezegun.api.StepTickTimeFactory` | دالة |
| `فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري_تيك` | `freezegun.api.StepTickTimeFactory.tick` | دالة |
| `فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري_حدّث_ستيب_ويدث` | `freezegun.api.StepTickTimeFactory.update_step_width` | دالة |
| `فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري_موف_إلى` | `freezegun.api.StepTickTimeFactory.move_to` | دالة |
| `فريز_جن_ابي_فاك_بيرف_كاونتير` | `freezegun.api.fake_perf_counter` | دالة |
| `فريز_جن_ابي_فاك_بيرف_كاونتير_نس` | `freezegun.api.fake_perf_counter_ns` | دالة |
| `فريز_جن_ابي_فاك_تاريخ` | `freezegun.api.FakeDate` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_تودي` | `freezegun.api.FakeDate.today` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ميتا` | `freezegun.api.FakeDateMeta` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت` | `freezegun.api.FakeDatetime` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_استيميزون` | `freezegun.api.FakeDatetime.astimezone` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_تاريخ` | `freezegun.api.FakeDatetime.date` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_تودي` | `freezegun.api.FakeDatetime.today` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_تيميستامب` | `freezegun.api.FakeDatetime.timestamp` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_فرومتيميستامب` | `freezegun.api.FakeDatetime.fromtimestamp` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_ميتا` | `freezegun.api.FakeDatetimeMeta` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_نو` | `freezegun.api.FakeDatetime.now` | دالة |
| `فريز_جن_ابي_فاك_تاريخ_ووقت_وتكنو` | `freezegun.api.FakeDatetime.utcnow` | دالة |
| `فريز_جن_ابي_فاك_جمتيم` | `freezegun.api.fake_gmtime` | دالة |
| `فريز_جن_ابي_فاك_سترفتيم` | `freezegun.api.fake_strftime` | دالة |
| `فريز_جن_ابي_فاك_لوكالتيم` | `freezegun.api.fake_localtime` | دالة |
| `فريز_جن_ابي_فاك_مونوتونيك` | `freezegun.api.fake_monotonic` | دالة |
| `فريز_جن_ابي_فاك_مونوتونيك_نس` | `freezegun.api.fake_monotonic_ns` | دالة |
| `فريز_جن_ابي_فاك_وقت` | `freezegun.api.fake_time` | دالة |
| `فريز_جن_ابي_فاك_وقت_نس` | `freezegun.api.fake_time_ns` | دالة |
| `فريز_جن_ابي_فروزين_تاريخ_وقت_فاكتوري` | `freezegun.api.FrozenDateTimeFactory` | دالة |
| `فريز_جن_ابي_فروزين_تاريخ_وقت_فاكتوري_تيك` | `freezegun.api.FrozenDateTimeFactory.tick` | دالة |
| `فريز_جن_ابي_فروزين_تاريخ_وقت_فاكتوري_موف_إلى` | `freezegun.api.FrozenDateTimeFactory.move_to` | دالة |
| `فريز_جن_ابي_فريز_وقت` | `freezegun.api.freeze_time` | دالة |
| `فريز_جن_ابي_كونفيرت_إلى_تيميزون_نيف` | `freezegun.api.convert_to_timezone_naive` | دالة |
| `فريز_جن_ابي_TYPE_تشيكينج` | `freezegun.api.TYPE_CHECKING` | ثابت |
