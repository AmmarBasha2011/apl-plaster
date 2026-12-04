"""مولّد تلقائياً — مكتبة plaster لـ APL.

مكتبة plaster للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plaster، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLASTER_FUNCS = {
    "بلاستير_بروتوكولس_IWSGI_بروتوكول": "plaster.protocols.IWSGIProtocol",
    "بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_اب": "plaster.protocols.IWSGIProtocol.get_wsgi_app",
    "بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_اب_سيتينجس": "plaster.protocols.IWSGIProtocol.get_wsgi_app_settings",
    "بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_سيرفير": "plaster.protocols.IWSGIProtocol.get_wsgi_server",
    "بلاستير_بروتوكولس_IWSGI_بروتوكول_جلب_وسجي_صفّي": "plaster.protocols.IWSGIProtocol.get_wsgi_filter",
    "بلاستير_لوديرس_جد_لوديرس": "plaster.loaders.find_loaders",
    "بلاستير_لوديرس_جلب_سيتينجس": "plaster.loaders.get_settings",
    "بلاستير_لوديرس_جلب_سيكتيونس": "plaster.loaders.get_sections",
    "بلاستير_لوديرس_جلب_لودير": "plaster.loaders.get_loader",
    "بلاستير_لوديرس_سيتوب_تسجيل": "plaster.loaders.setup_logging",
    "بلاستير_لوديرس_ينتري_بوينت_لودير_معلومات": "plaster.loaders.EntryPointLoaderInfo",
    "بلاستير_لوديرس_ينتري_بوينت_لودير_معلومات_حمّل": "plaster.loaders.EntryPointLoaderInfo.load",
    "بلاستير_وري_بارس_وري": "plaster.uri.parse_uri",
    "بلاستير_وري_بلاستير_URL": "plaster.uri.PlasterURL",
    "بلاستير_يكسيبتيونس_بلاستير_خطأ": "plaster.exceptions.PlasterError",
    "بلاستير_يكسيبتيونس_لودير_نوت_فاوند": "plaster.exceptions.LoaderNotFound",
    "بلاستير_يكسيبتيونس_مولتيبل_لوديرس_فاوند": "plaster.exceptions.MultipleLoadersFound",
    "بلاستير_يكسيبتيونس_ينفاليد_URI": "plaster.exceptions.InvalidURI",
    "بلاستير_ينتيرفاسيس_I_لودير": "plaster.interfaces.ILoader",
    "بلاستير_ينتيرفاسيس_I_لودير_جلب_سيتينجس": "plaster.interfaces.ILoader.get_settings",
    "بلاستير_ينتيرفاسيس_I_لودير_جلب_سيكتيونس": "plaster.interfaces.ILoader.get_sections",
    "بلاستير_ينتيرفاسيس_I_لودير_سيتوب_تسجيل": "plaster.interfaces.ILoader.setup_logging",
    "بلاستير_ينتيرفاسيس_I_لودير_فاكتوري": "plaster.interfaces.ILoaderFactory",
    "بلاستير_ينتيرفاسيس_I_لودير_معلومات": "plaster.interfaces.ILoaderInfo",
    "بلاستير_ينتيرفاسيس_I_لودير_معلومات_حمّل": "plaster.interfaces.ILoaderInfo.load",
}

PLASTER_CONSTS = {
}

IMPORT_MODULES = ['plaster', 'plaster.exceptions', 'plaster.interfaces', 'plaster.loaders', 'plaster.protocols', 'plaster.uri']
IMPORT_CHECK = r"(?<![\w.])(?:plaster)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLASTER_HELP = [
    "# plaster - مكتبة plaster للغة APL",
]

_PLASTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plaster_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLASTER_CONSTS:
        return PLASTER_CONSTS[word]
    if word in PLASTER_FUNCS:
        return PLASTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLASTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLASTER_TOKEN.sub(_plaster_replace, text)
