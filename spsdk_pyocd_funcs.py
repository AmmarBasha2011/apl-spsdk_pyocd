"""مولّد تلقائياً — مكتبة spsdk_pyocd لـ APL.

مكتبة spsdk_pyocd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spsdk_pyocd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPSDK_PYOCD_FUNCS = {
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD": "spsdk_pyocd.probe.DebugProbePyOCD",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_أغلق": "spsdk_pyocd.probe.DebugProbePyOCD.close",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_اسيرت_ريسيت_سطر": "spsdk_pyocd.probe.DebugProbePyOCD.assert_reset_line",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_افتح": "spsdk_pyocd.probe.DebugProbePyOCD.open",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_تراك_كس_اقرأ": "spsdk_pyocd.probe.DebugProbePyOCD.trace_cs_read",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_تراك_كس_اكتب": "spsdk_pyocd.probe.DebugProbePyOCD.trace_cs_write",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_جلب_كونيكتيد_بروبيس": "spsdk_pyocd.probe.DebugProbePyOCD.get_connected_probes",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_ريسيت": "spsdk_pyocd.probe.DebugProbePyOCD.reset",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_كوريسيغت_ريج_اقرأ": "spsdk_pyocd.probe.DebugProbePyOCD.coresight_reg_read",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_كوريسيغت_ريج_اكتب": "spsdk_pyocd.probe.DebugProbePyOCD.coresight_reg_write",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_كونيكت": "spsdk_pyocd.probe.DebugProbePyOCD.connect",
    "سبسدك_بيوكد_بروتوكولس_جلب_ديبوج_بروب_بروتوكول": "spsdk_pyocd.protocols.get_debug_probe_protocol",
    "سبسدك_بيوكد_بروتوكولس_ديبوج_بروب_بروتوكول": "spsdk_pyocd.protocols.DebugProbeProtocol",
    "سبسدك_بيوكد_بروتوكولس_ديبوج_بروب_بروتوكول_فروم_لابيل": "spsdk_pyocd.protocols.DebugProbeProtocol.from_label",
    "سبسدك_بيوكد_بروتوكولس_ديبوج_بروب_بروتوكول_لابيلس": "spsdk_pyocd.protocols.DebugProbeProtocol.labels",
}

SPSDK_PYOCD_CONSTS = {
    "سبسدك_بيوكد_MIN_SPSDK_فيرسيون_STR": "spsdk_pyocd.MIN_SPSDK_VERSION_STR",
    "سبسدك_بيوكد_بروب_TRACE_ينابل": "spsdk_pyocd.probe.TRACE_ENABLE",
    "سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_NAME": "spsdk_pyocd.probe.DebugProbePyOCD.NAME",
}

IMPORT_MODULES = ['spsdk_pyocd', 'spsdk_pyocd.probe', 'spsdk_pyocd.protocols']
IMPORT_CHECK = r"(?<![\w.])(?:spsdk_pyocd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPSDK_PYOCD_HELP = [
    "# spsdk_pyocd - مكتبة spsdk_pyocd للغة APL",
]

_SPSDK_PYOCD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spsdk_pyocd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPSDK_PYOCD_CONSTS:
        return SPSDK_PYOCD_CONSTS[word]
    if word in SPSDK_PYOCD_FUNCS:
        return SPSDK_PYOCD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPSDK_PYOCD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPSDK_PYOCD_TOKEN.sub(_spsdk_pyocd_replace, text)
