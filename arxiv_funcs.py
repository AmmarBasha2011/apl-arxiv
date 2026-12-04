"""مولّد تلقائياً — مكتبة arxiv لـ APL.

مكتبة arxiv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arxiv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARXIV_FUNCS = {
    "اركسيف_HTTP_خطأ": "arxiv.HTTPError",
    "اركسيف_اركسيف_خطأ": "arxiv.ArxivError",
    "اركسيف_رتّب_كريتيريون": "arxiv.SortCriterion",
    "اركسيف_رتّب_وردير": "arxiv.SortOrder",
    "اركسيف_سيرتش": "arxiv.Search",
    "اركسيف_كلينت": "arxiv.Client",
    "اركسيف_كلينت_ريسولتس": "arxiv.Client.results",
    "اركسيف_نتيجة": "arxiv.Result",
    "اركسيف_نتيجة_جلب_شورت_يد": "arxiv.Result.get_short_id",
    "اركسيف_نتيجة_ساورك_ورل": "arxiv.Result.source_url",
    "اركسيف_ونيكسبيكتيد_يمبتي_باج_خطأ": "arxiv.UnexpectedEmptyPageError",
}

ARXIV_CONSTS = {
}

IMPORT_MODULES = ['arxiv']
IMPORT_CHECK = r"(?<![\w.])(?:arxiv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARXIV_HELP = [
    "# arxiv - مكتبة arxiv للغة APL",
]

_ARXIV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arxiv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARXIV_CONSTS:
        return ARXIV_CONSTS[word]
    if word in ARXIV_FUNCS:
        return ARXIV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARXIV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARXIV_TOKEN.sub(_arxiv_replace, text)
