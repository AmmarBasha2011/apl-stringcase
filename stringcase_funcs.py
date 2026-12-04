"""مولّد تلقائياً — مكتبة stringcase لـ APL.

مكتبة stringcase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stringcase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRINGCASE_FUNCS = {
    "سترينجكاس_الفانومكاس": "stringcase.alphanumcase",
    "سترينجكاس_باثكاس": "stringcase.pathcase",
    "سترينجكاس_باسكالكاس": "stringcase.pascalcase",
    "سترينجكاس_باكسلاشكاس": "stringcase.backslashcase",
    "سترينجكاس_تريمكاس": "stringcase.trimcase",
    "سترينجكاس_تيتليكاس": "stringcase.titlecase",
    "سترينجكاس_دوتكاس": "stringcase.dotcase",
    "سترينجكاس_سبينالكاس": "stringcase.spinalcase",
    "سترينجكاس_سناكيكاس": "stringcase.snakecase",
    "سترينجكاس_سينتينسيكاس": "stringcase.sentencecase",
    "سترينجكاس_كابيتالكاس": "stringcase.capitalcase",
    "سترينجكاس_كاميلكاس": "stringcase.camelcase",
    "سترينجكاس_كونستكاس": "stringcase.constcase",
    "سترينجكاس_لويركاس": "stringcase.lowercase",
    "سترينجكاس_وبيركاس": "stringcase.uppercase",
}

STRINGCASE_CONSTS = {
}

IMPORT_MODULES = ['stringcase']
IMPORT_CHECK = r"(?<![\w.])(?:stringcase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRINGCASE_HELP = [
    "# stringcase - مكتبة stringcase للغة APL",
]

_STRINGCASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stringcase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRINGCASE_CONSTS:
        return STRINGCASE_CONSTS[word]
    if word in STRINGCASE_FUNCS:
        return STRINGCASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRINGCASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRINGCASE_TOKEN.sub(_stringcase_replace, text)
