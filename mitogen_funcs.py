"""مولّد تلقائياً — مكتبة mitogen لـ APL.

مكتبة ansible_mitogen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansible_mitogen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MITOGEN_FUNCS = {
    "انسيبل_ميتوجين_افينيتي_بوليسي": "ansible_mitogen.affinity.Policy",
    "انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_سوبروسيس": "ansible_mitogen.affinity.Policy.assign_subprocess",
    "انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_كونترولير": "ansible_mitogen.affinity.Policy.assign_controller",
    "انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_موكسبروسيس": "ansible_mitogen.affinity.Policy.assign_muxprocess",
    "انسيبل_ميتوجين_افينيتي_بوليسي_اسيجن_وركير": "ansible_mitogen.affinity.Policy.assign_worker",
    "انسيبل_ميتوجين_افينيتي_ثابت_بوليسي": "ansible_mitogen.affinity.FixedPolicy",
    "انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_سوبروسيس": "ansible_mitogen.affinity.FixedPolicy.assign_subprocess",
    "انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_كونترولير": "ansible_mitogen.affinity.FixedPolicy.assign_controller",
    "انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_موكسبروسيس": "ansible_mitogen.affinity.FixedPolicy.assign_muxprocess",
    "انسيبل_ميتوجين_افينيتي_ثابت_بوليسي_اسيجن_وركير": "ansible_mitogen.affinity.FixedPolicy.assign_worker",
    "انسيبل_ميتوجين_افينيتي_حالة": "ansible_mitogen.affinity.State",
    "انسيبل_ميتوجين_افينيتي_سيم_ت": "ansible_mitogen.affinity.sem_t",
    "انسيبل_ميتوجين_افينيتي_سيم_ت_اكوير": "ansible_mitogen.affinity.sem_t.acquire",
    "انسيبل_ميتوجين_افينيتي_سيم_ت_ريليس": "ansible_mitogen.affinity.sem_t.release",
    "انسيبل_ميتوجين_افينيتي_سيم_ت_ينيت": "ansible_mitogen.affinity.sem_t.init",
    "انسيبل_ميتوجين_افينيتي_لينوكس_بوليسي": "ansible_mitogen.affinity.LinuxPolicy",
    "انسيبل_ميتوجين_بارسينج_بارس_سكريبت_ينتيربريتير": "ansible_mitogen.parsing.parse_script_interpreter",
    "انسيبل_ميتوجين_بارسينج_بارس_هاشبانج": "ansible_mitogen.parsing.parse_hashbang",
    "انسيبل_ميتوجين_كومبات_سيكس_ريريس": "ansible_mitogen.compat.six.reraise",
    "انسيبل_ميتوجين_كومبات_سيكس_ويث_ميتاكلاس": "ansible_mitogen.compat.six.with_metaclass",
    "انسيبل_ميتوجين_مودول_فيندير_جد": "ansible_mitogen.module_finder.find",
    "انسيبل_ميتوجين_مودول_فيندير_جد_ريلاتيف": "ansible_mitogen.module_finder.find_relative",
    "انسيبل_ميتوجين_مودول_فيندير_جلب_فولنام": "ansible_mitogen.module_finder.get_fullname",
    "انسيبل_ميتوجين_مودول_فيندير_جلب_كود": "ansible_mitogen.module_finder.get_code",
    "انسيبل_ميتوجين_مودول_فيندير_سكان": "ansible_mitogen.module_finder.scan",
    "انسيبل_ميتوجين_مودول_فيندير_سكان_فرومليست": "ansible_mitogen.module_finder.scan_fromlist",
    "انسيبل_ميتوجين_مودول_فيندير_مودول": "ansible_mitogen.module_finder.Module",
    "انسيبل_ميتوجين_مودول_فيندير_هل_بكج": "ansible_mitogen.module_finder.is_pkg",
    "انسيبل_ميتوجين_مودول_فيندير_والك_يمبورتس": "ansible_mitogen.module_finder.walk_imports",
}

MITOGEN_CONSTS = {
    "انسيبل_ميتوجين_مودول_فيندير_بريفيكس": "ansible_mitogen.module_finder.PREFIX",
}

IMPORT_MODULES = ['ansible_mitogen', 'ansible_mitogen.affinity', 'ansible_mitogen.compat.six', 'ansible_mitogen.module_finder', 'ansible_mitogen.parsing']
IMPORT_CHECK = r"(?<![\w.])(?:ansible_mitogen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MITOGEN_HELP = [
    "# mitogen - مكتبة ansible_mitogen للغة APL",
]

_MITOGEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mitogen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MITOGEN_CONSTS:
        return MITOGEN_CONSTS[word]
    if word in MITOGEN_FUNCS:
        return MITOGEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MITOGEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MITOGEN_TOKEN.sub(_mitogen_replace, text)
