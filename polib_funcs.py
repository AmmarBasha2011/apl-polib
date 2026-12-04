"""مولّد تلقائياً — مكتبة polib لـ APL.

مكتبة polib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية polib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POLIB_FUNCS = {
    "بوليب_MO_ملف": "polib.MOFile",
    "بوليب_MO_ملف_بيرسينت_ترانسلاتيد": "polib.MOFile.percent_translated",
    "بوليب_MO_ملف_ترانسلاتيد_ينتريس": "polib.MOFile.translated_entries",
    "بوليب_MO_ملف_ساف": "polib.MOFile.save",
    "بوليب_MO_ملف_ساف_اس_بوفيل": "polib.MOFile.save_as_pofile",
    "بوليب_MO_ملف_فوزي_ينتريس": "polib.MOFile.fuzzy_entries",
    "بوليب_MO_ملف_وبسوليت_ينتريس": "polib.MOFile.obsolete_entries",
    "بوليب_MO_ملف_ونترانسلاتيد_ينتريس": "polib.MOFile.untranslated_entries",
    "بوليب_MO_ينتري": "polib.MOEntry",
    "بوليب_PO_ملف": "polib.POFile",
    "بوليب_PO_ملف_بيرسينت_ترانسلاتيد": "polib.POFile.percent_translated",
    "بوليب_PO_ملف_ترانسلاتيد_ينتريس": "polib.POFile.translated_entries",
    "بوليب_PO_ملف_ساف_اس_موفيل": "polib.POFile.save_as_mofile",
    "بوليب_PO_ملف_فوزي_ينتريس": "polib.POFile.fuzzy_entries",
    "بوليب_PO_ملف_ميرج": "polib.POFile.merge",
    "بوليب_PO_ملف_وبسوليت_ينتريس": "polib.POFile.obsolete_entries",
    "بوليب_PO_ملف_ونترانسلاتيد_ينتريس": "polib.POFile.untranslated_entries",
    "بوليب_PO_ينتري": "polib.POEntry",
    "بوليب_PO_ينتري_ترانسلاتيد": "polib.POEntry.translated",
    "بوليب_PO_ينتري_ميرج": "polib.POEntry.merge",
    "بوليب_ب": "polib.b",
    "بوليب_بوفيل": "polib.pofile",
    "بوليب_ديتيكت_ينكودينج": "polib.detect_encoding",
    "بوليب_طبيعي_رتّب": "polib.natural_sort",
    "بوليب_موفيل": "polib.mofile",
    "بوليب_و": "polib.u",
    "بوليب_ونيسكاب": "polib.unescape",
    "بوليب_يسكاب": "polib.escape",
}

POLIB_CONSTS = {
    "بوليب_MO_ملف_MAGIC": "polib.MOFile.MAGIC",
    "بوليب_MO_ملف_MAGIC_سوابيد": "polib.MOFile.MAGIC_SWAPPED",
    "بوليب_PY3": "polib.PY3",
}

IMPORT_MODULES = ['polib']
IMPORT_CHECK = r"(?<![\w.])(?:polib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POLIB_HELP = [
    "# polib - مكتبة polib للغة APL",
]

_POLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _polib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POLIB_CONSTS:
        return POLIB_CONSTS[word]
    if word in POLIB_FUNCS:
        return POLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POLIB_TOKEN.sub(_polib_replace, text)
