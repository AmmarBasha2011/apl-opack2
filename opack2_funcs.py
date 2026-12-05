"""مولّد تلقائياً — مكتبة opack2 لـ APL.

مكتبة opack2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opack2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPACK2_FUNCS = {
    "وباك_2_وباك_دومبس": "opack2.opack.dumps",
    "وباك_2_وباك_لودس": "opack2.opack.loads",
    "وباك_2_وبجيكت_أنواع_O_باك_وبجيكت_نوع": "opack2.object_types.OPackObjectType",
    "وباك_2_وبجيكت_أنواع_O_باك_وبجيكت_نوع_جلب_نوع": "opack2.object_types.OPackObjectType.get_type",
    "وباك_2_وبجيكت_أنواع_تيرميناتور_وبجيكت": "opack2.object_types.TerminatorObject",
    "وباك_2_يكسيبتيونس_O_باك_استثناء": "opack2.exceptions.OPackException",
    "وباك_2_يكسيبتيونس_بايتات_تو_لارج_خطأ": "opack2.exceptions.BytesTooLargeError",
    "وباك_2_يكسيبتيونس_ينتيجير_اوت_من_باوندس_خطأ": "opack2.exceptions.IntegerOutOfBoundsError",
    "وباك_2_يكسيبتيونس_ينفاليد_نوع_خطأ": "opack2.exceptions.InvalidTypeError",
}

OPACK2_CONSTS = {
    "وباك_2_وباك_BACK_ريفيرينك_ينلين_MAX": "opack2.opack.BACK_REFERENCE_INLINE_MAX",
    "وباك_2_وباك_BYTES_ينلين_MAX": "opack2.opack.BYTES_INLINE_MAX",
    "وباك_2_وباك_تيرميناتور_TYPE": "opack2.opack.TERMINATOR_TYPE",
    "وباك_2_وباك_نص_ينلين_MAX": "opack2.opack.STRING_INLINE_MAX",
}

IMPORT_MODULES = ['opack2', 'opack2.exceptions', 'opack2.object_types', 'opack2.opack']
IMPORT_CHECK = r"(?<![\w.])(?:opack2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPACK2_HELP = [
    "# opack2 - مكتبة opack2 للغة APL",
]

_OPACK2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opack2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPACK2_CONSTS:
        return OPACK2_CONSTS[word]
    if word in OPACK2_FUNCS:
        return OPACK2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPACK2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPACK2_TOKEN.sub(_opack2_replace, text)
