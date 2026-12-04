"""مولّد تلقائياً — مكتبة freezegun لـ APL.

تجميد الوقت في الاختبارات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية freezegun، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FREEZEGUN_FUNCS = {
    "فريز_جن_إعداد_ريسيت_إعداد": "freezegun.config.reset_config",
    "فريز_جن_إعداد_سيتينجس": "freezegun.config.Settings",
    "فريز_جن_إعداد_كونفيجور": "freezegun.config.configure",
    "فريز_جن_إعداد_كونفيجوراتيون_خطأ": "freezegun.config.ConfigurationError",
    "فريز_جن_ابي_ادابت_تاريخ": "freezegun.api.adapt_date",
    "فريز_جن_ابي_ادابت_تاريخ_ووقت": "freezegun.api.adapt_datetime",
    "فريز_جن_ابي_بيكل_فاك_تاريخ": "freezegun.api.pickle_fake_date",
    "فريز_جن_ابي_بيكل_فاك_تاريخ_ووقت": "freezegun.api.pickle_fake_datetime",
    "فريز_جن_ابي_تاريخ_إلى_فاكيدات": "freezegun.api.date_to_fakedate",
    "فريز_جن_ابي_تاريخ_ووقت_إلى_فاكيداتيتيم": "freezegun.api.datetime_to_fakedatetime",
    "فريز_جن_ابي_تيكينج_تاريخ_وقت_فاكتوري": "freezegun.api.TickingDateTimeFactory",
    "فريز_جن_ابي_تيكينج_تاريخ_وقت_فاكتوري_تيك": "freezegun.api.TickingDateTimeFactory.tick",
    "فريز_جن_ابي_تيكينج_تاريخ_وقت_فاكتوري_موف_إلى": "freezegun.api.TickingDateTimeFactory.move_to",
    "فريز_جن_ابي_جلب_كورينت_وقت": "freezegun.api.get_current_time",
    "فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري": "freezegun.api.StepTickTimeFactory",
    "فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري_تيك": "freezegun.api.StepTickTimeFactory.tick",
    "فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري_حدّث_ستيب_ويدث": "freezegun.api.StepTickTimeFactory.update_step_width",
    "فريز_جن_ابي_ستيب_تيك_وقت_فاكتوري_موف_إلى": "freezegun.api.StepTickTimeFactory.move_to",
    "فريز_جن_ابي_فاك_بيرف_كاونتير": "freezegun.api.fake_perf_counter",
    "فريز_جن_ابي_فاك_بيرف_كاونتير_نس": "freezegun.api.fake_perf_counter_ns",
    "فريز_جن_ابي_فاك_تاريخ": "freezegun.api.FakeDate",
    "فريز_جن_ابي_فاك_تاريخ_تودي": "freezegun.api.FakeDate.today",
    "فريز_جن_ابي_فاك_تاريخ_ميتا": "freezegun.api.FakeDateMeta",
    "فريز_جن_ابي_فاك_تاريخ_ووقت": "freezegun.api.FakeDatetime",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_استيميزون": "freezegun.api.FakeDatetime.astimezone",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_تاريخ": "freezegun.api.FakeDatetime.date",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_تودي": "freezegun.api.FakeDatetime.today",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_تيميستامب": "freezegun.api.FakeDatetime.timestamp",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_فرومتيميستامب": "freezegun.api.FakeDatetime.fromtimestamp",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_ميتا": "freezegun.api.FakeDatetimeMeta",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_نو": "freezegun.api.FakeDatetime.now",
    "فريز_جن_ابي_فاك_تاريخ_ووقت_وتكنو": "freezegun.api.FakeDatetime.utcnow",
    "فريز_جن_ابي_فاك_جمتيم": "freezegun.api.fake_gmtime",
    "فريز_جن_ابي_فاك_سترفتيم": "freezegun.api.fake_strftime",
    "فريز_جن_ابي_فاك_لوكالتيم": "freezegun.api.fake_localtime",
    "فريز_جن_ابي_فاك_مونوتونيك": "freezegun.api.fake_monotonic",
    "فريز_جن_ابي_فاك_مونوتونيك_نس": "freezegun.api.fake_monotonic_ns",
    "فريز_جن_ابي_فاك_وقت": "freezegun.api.fake_time",
    "فريز_جن_ابي_فاك_وقت_نس": "freezegun.api.fake_time_ns",
    "فريز_جن_ابي_فروزين_تاريخ_وقت_فاكتوري": "freezegun.api.FrozenDateTimeFactory",
    "فريز_جن_ابي_فروزين_تاريخ_وقت_فاكتوري_تيك": "freezegun.api.FrozenDateTimeFactory.tick",
    "فريز_جن_ابي_فروزين_تاريخ_وقت_فاكتوري_موف_إلى": "freezegun.api.FrozenDateTimeFactory.move_to",
    "فريز_جن_ابي_فريز_وقت": "freezegun.api.freeze_time",
    "فريز_جن_ابي_كونفيرت_إلى_تيميزون_نيف": "freezegun.api.convert_to_timezone_naive",
}

FREEZEGUN_CONSTS = {
    "فريز_جن_ابي_TYPE_تشيكينج": "freezegun.api.TYPE_CHECKING",
}

IMPORT_MODULES = ['freezegun', 'freezegun.api', 'freezegun.config']
IMPORT_CHECK = r"(?<![\w.])(?:freezegun)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FREEZEGUN_HELP = [
    "# freezegun - تجميد الوقت في الاختبارات",
]

_FREEZEGUN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _freezegun_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FREEZEGUN_CONSTS:
        return FREEZEGUN_CONSTS[word]
    if word in FREEZEGUN_FUNCS:
        return FREEZEGUN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FREEZEGUN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FREEZEGUN_TOKEN.sub(_freezegun_replace, text)
