"""مولّد تلقائياً — مكتبة easyprocess لـ APL.

مكتبة easyprocess للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية easyprocess، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EASYPROCESS_FUNCS = {
    "يسيبروسيس_ونيكوديوتيل_قسّم_كوماند": "easyprocess.unicodeutil.split_command",
    "يسيبروسيس_ونيكوديوتيل_ونيديكود": "easyprocess.unicodeutil.unidecode",
    "يسيبروسيس_ونيكوديوتيل_يسي_بروسيس_ونيكود_خطأ": "easyprocess.unicodeutil.EasyProcessUnicodeError",
    "يسيبروسيس_يسي_بروسيس": "easyprocess.EasyProcess",
    "يسيبروسيس_يسي_بروسيس_إيقاف": "easyprocess.EasyProcess.stop",
    "يسيبروسيس_يسي_بروسيس_استدعاء": "easyprocess.EasyProcess.call",
    "يسيبروسيس_يسي_بروسيس_انتظار": "easyprocess.EasyProcess.wait",
    "يسيبروسيس_يسي_بروسيس_بدء": "easyprocess.EasyProcess.start",
    "يسيبروسيس_يسي_بروسيس_خطأ": "easyprocess.EasyProcessError",
    "يسيبروسيس_يسي_بروسيس_سيندستوب": "easyprocess.EasyProcess.sendstop",
    "يسيبروسيس_يسي_بروسيس_نوم": "easyprocess.EasyProcess.sleep",
    "يسيبروسيس_يسي_بروسيس_هل_اليف": "easyprocess.EasyProcess.is_alive",
    "يسيبروسيس_يسي_بروسيس_وراب": "easyprocess.EasyProcess.wrap",
}

EASYPROCESS_CONSTS = {
}

IMPORT_MODULES = ['easyprocess', 'easyprocess.unicodeutil']
IMPORT_CHECK = r"(?<![\w.])(?:easyprocess)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EASYPROCESS_HELP = [
    "# easyprocess - مكتبة easyprocess للغة APL",
]

_EASYPROCESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _easyprocess_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EASYPROCESS_CONSTS:
        return EASYPROCESS_CONSTS[word]
    if word in EASYPROCESS_FUNCS:
        return EASYPROCESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EASYPROCESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EASYPROCESS_TOKEN.sub(_easyprocess_replace, text)
