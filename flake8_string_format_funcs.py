"""مولّد تلقائياً — مكتبة flake8_string_format لـ APL.

مكتبة flake8_string_format للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_string_format، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_STRING_FORMAT_FUNCS = {
    "فلاك_8_نص_فورمات_نص_فورمات_تشيكير": "flake8_string_format.StringFormatChecker",
    "فلاك_8_نص_فورمات_نص_فورمات_تشيكير_جلب_فيلدس": "flake8_string_format.StringFormatChecker.get_fields",
    "فلاك_8_نص_فورمات_نص_فورمات_تشيكير_شغّل": "flake8_string_format.StringFormatChecker.run",
    "فلاك_8_نص_فورمات_نص_فيسيتور": "flake8_string_format.TextVisitor",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_استدعاء": "flake8_string_format.TextVisitor.visit_Call",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_بايتات": "flake8_string_format.TextVisitor.visit_Bytes",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_فونكتيون_ديف": "flake8_string_format.TextVisitor.visit_FunctionDef",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_كلاس_ديف": "flake8_string_format.TextVisitor.visit_ClassDef",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_كونستانت": "flake8_string_format.TextVisitor.visit_Constant",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_مودول": "flake8_string_format.TextVisitor.visit_Module",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_نص": "flake8_string_format.TextVisitor.visit_Str",
    "فلاك_8_نص_فورمات_نص_فيسيتور_فيسيت_يكسبر": "flake8_string_format.TextVisitor.visit_Expr",
    "فلاك_8_نص_فورمات_نص_فيسيتور_هل_أساس_نص": "flake8_string_format.TextVisitor.is_base_string",
}

FLAKE8_STRING_FORMAT_CONSTS = {
}

IMPORT_MODULES = ['flake8_string_format']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_string_format)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_STRING_FORMAT_HELP = [
    "# flake8_string_format - مكتبة flake8_string_format للغة APL",
]

_FLAKE8_STRING_FORMAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_string_format_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_STRING_FORMAT_CONSTS:
        return FLAKE8_STRING_FORMAT_CONSTS[word]
    if word in FLAKE8_STRING_FORMAT_FUNCS:
        return FLAKE8_STRING_FORMAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_STRING_FORMAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_STRING_FORMAT_TOKEN.sub(_flake8_string_format_replace, text)
