"""مولّد تلقائياً — مكتبة iso18245 لـ APL.

مكتبة iso18245 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iso18245، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISO18245_FUNCS = {
    "مكتبة_MCC": "iso18245.MCC",
    "مكتبة_MCC_مدى": "iso18245.MCCRange",
    "مكتبة_MCC_نوت_فاوند": "iso18245.MCCNotFound",
    "مكتبة_جلب_كل_مكس": "iso18245.get_all_mccs",
    "مكتبة_جلب_كل_مكس_قاموس": "iso18245.get_all_mccs_dict",
    "مكتبة_جلب_كل_مكس_ين_مدى": "iso18245.get_all_mccs_in_range",
    "مكتبة_جلب_مك": "iso18245.get_mcc",
    "مكتبة_جلب_مك_مدى": "iso18245.get_mcc_range",
    "مكتبة_فاليدات_مك": "iso18245.validate_mcc",
    "مكتبة_ينفاليد_MCC": "iso18245.InvalidMCC",
}

ISO18245_CONSTS = {
    "مكتبة_ISO_فيرسيون_YEAR": "iso18245.ISO_VERSION_YEAR",
}

IMPORT_MODULES = ['iso18245']
IMPORT_CHECK = r"(?<![\w.])(?:iso18245)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISO18245_HELP = [
    "# iso18245 - مكتبة iso18245 للغة APL",
]

_ISO18245_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iso18245_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISO18245_CONSTS:
        return ISO18245_CONSTS[word]
    if word in ISO18245_FUNCS:
        return ISO18245_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISO18245_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISO18245_TOKEN.sub(_iso18245_replace, text)
