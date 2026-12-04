"""مولّد تلقائياً — مكتبة pygelf لـ APL.

مكتبة pygelf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygelf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGELF_FUNCS = {
    "بيجيلف_جيلف_أضف_يكسترا_فيلدس": "pygelf.gelf.add_extra_fields",
    "بيجيلف_جيلف_باك": "pygelf.gelf.pack",
    "بيجيلف_جيلف_قسّم": "pygelf.gelf.split",
    "بيجيلف_جيلف_ماك": "pygelf.gelf.make",
    "بيجيلف_جيلف_وبجيكت_إلى_جسون": "pygelf.gelf.object_to_json",
    "بيجيلف_هاندليرس_أساس_هاندلير": "pygelf.handlers.BaseHandler",
    "بيجيلف_هاندليرس_أساس_هاندلير_كونفيرت_ريكورد_إلى_جيلف": "pygelf.handlers.BaseHandler.convert_record_to_gelf",
    "بيجيلف_هاندليرس_جيلف_تكب_هاندلير": "pygelf.handlers.GelfTcpHandler",
    "بيجيلف_هاندليرس_جيلف_تكب_هاندلير_ماك_بيكل": "pygelf.handlers.GelfTcpHandler.makePickle",
    "بيجيلف_هاندليرس_جيلف_تلس_هاندلير": "pygelf.handlers.GelfTlsHandler",
    "بيجيلف_هاندليرس_جيلف_تلس_هاندلير_ماك_سوكيت": "pygelf.handlers.GelfTlsHandler.makeSocket",
    "بيجيلف_هاندليرس_جيلف_هتب_هاندلير": "pygelf.handlers.GelfHttpHandler",
    "بيجيلف_هاندليرس_جيلف_هتب_هاندلير_يميت": "pygelf.handlers.GelfHttpHandler.emit",
    "بيجيلف_هاندليرس_جيلف_هتبس_هاندلير": "pygelf.handlers.GelfHttpsHandler",
    "بيجيلف_هاندليرس_جيلف_هتبس_هاندلير_يميت": "pygelf.handlers.GelfHttpsHandler.emit",
    "بيجيلف_هاندليرس_جيلف_ودب_هاندلير": "pygelf.handlers.GelfUdpHandler",
    "بيجيلف_هاندليرس_جيلف_ودب_هاندلير_سيند": "pygelf.handlers.GelfUdpHandler.send",
    "بيجيلف_هاندليرس_جيلف_ودب_هاندلير_ماك_بيكل": "pygelf.handlers.GelfUdpHandler.makePickle",
}

PYGELF_CONSTS = {
}

IMPORT_MODULES = ['pygelf', 'pygelf.gelf', 'pygelf.handlers']
IMPORT_CHECK = r"(?<![\w.])(?:pygelf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGELF_HELP = [
    "# pygelf - مكتبة pygelf للغة APL",
]

_PYGELF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygelf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGELF_CONSTS:
        return PYGELF_CONSTS[word]
    if word in PYGELF_FUNCS:
        return PYGELF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGELF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGELF_TOKEN.sub(_pygelf_replace, text)
