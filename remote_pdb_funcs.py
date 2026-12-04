"""مولّد تلقائياً — مكتبة remote_pdb لـ APL.

مكتبة remote_pdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية remote_pdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REMOTE_PDB_FUNCS = {
    "ريموت_بدب_ريموت_بدب": "remote_pdb.RemotePdb",
    "ريموت_بدب_ريموت_بدب_دو_ق": "remote_pdb.RemotePdb.do_q",
    "ريموت_بدب_ريموت_بدب_دو_كويت": "remote_pdb.RemotePdb.do_quit",
    "ريموت_بدب_ريموت_بدب_دو_يكسيت": "remote_pdb.RemotePdb.do_exit",
    "ريموت_بدب_ريموت_بدب_ضبط_تراك": "remote_pdb.RemotePdb.set_trace",
    "ريموت_بدب_ضبط_تراك": "remote_pdb.set_trace",
    "ريموت_بدب_كري": "remote_pdb.cry",
    "ريموت_بدب_لف2كرلف_ملف_غلاف": "remote_pdb.LF2CRLF_FileWrapper",
    "ريموت_بدب_لف2كرلف_ملف_غلاف_اكتب": "remote_pdb.LF2CRLF_FileWrapper.write",
    "ريموت_بدب_لف2كرلف_ملف_غلاف_وريتيلينيس": "remote_pdb.LF2CRLF_FileWrapper.writelines",
}

REMOTE_PDB_CONSTS = {
    "ريموت_بدب_PY3": "remote_pdb.PY3",
}

IMPORT_MODULES = ['remote_pdb']
IMPORT_CHECK = r"(?<![\w.])(?:remote_pdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REMOTE_PDB_HELP = [
    "# remote_pdb - مكتبة remote_pdb للغة APL",
]

_REMOTE_PDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _remote_pdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REMOTE_PDB_CONSTS:
        return REMOTE_PDB_CONSTS[word]
    if word in REMOTE_PDB_FUNCS:
        return REMOTE_PDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REMOTE_PDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REMOTE_PDB_TOKEN.sub(_remote_pdb_replace, text)
