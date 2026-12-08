"""مولّد تلقائياً — مكتبة oppulence_paperless_sdk لـ APL.

مكتبة simstudio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simstudio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPPULENCE_PAPERLESS_SDK_FUNCS = {
    "سيمستوديو_اسينك_يكسيكوتيون_نتيجة": "simstudio.AsyncExecutionResult",
    "سيمستوديو_سيم_ستوديو_خطأ": "simstudio.SimStudioError",
    "سيمستوديو_سيم_ستوديو_كلينت": "simstudio.SimStudioClient",
    "سيمستوديو_سيم_ستوديو_كلينت_أغلق": "simstudio.SimStudioClient.close",
    "سيمستوديو_سيم_ستوديو_كلينت_جلب_جوب_ستاتوس": "simstudio.SimStudioClient.get_job_status",
    "سيمستوديو_سيم_ستوديو_كلينت_جلب_معدل_حد_معلومات": "simstudio.SimStudioClient.get_rate_limit_info",
    "سيمستوديو_سيم_ستوديو_كلينت_جلب_وركفلو_ستاتوس": "simstudio.SimStudioClient.get_workflow_status",
    "سيمستوديو_سيم_ستوديو_كلينت_جلب_وساج_ليميتس": "simstudio.SimStudioClient.get_usage_limits",
    "سيمستوديو_سيم_ستوديو_كلينت_ضبط_أساس_ورل": "simstudio.SimStudioClient.set_base_url",
    "سيمستوديو_سيم_ستوديو_كلينت_ضبط_ابي_مفتاح": "simstudio.SimStudioClient.set_api_key",
    "سيمستوديو_سيم_ستوديو_كلينت_فاليدات_وركفلو": "simstudio.SimStudioClient.validate_workflow",
    "سيمستوديو_سيم_ستوديو_كلينت_يكسيكوت_وركفلو": "simstudio.SimStudioClient.execute_workflow",
    "سيمستوديو_سيم_ستوديو_كلينت_يكسيكوت_وركفلو_تزامن": "simstudio.SimStudioClient.execute_workflow_sync",
    "سيمستوديو_سيم_ستوديو_كلينت_يكسيكوت_ويث_إعادة_محاولة": "simstudio.SimStudioClient.execute_with_retry",
    "سيمستوديو_معدل_حد_ستاتوس": "simstudio.RateLimitStatus",
    "سيمستوديو_معدل_حد_معلومات": "simstudio.RateLimitInfo",
    "سيمستوديو_وركفلو_ستاتوس": "simstudio.WorkflowStatus",
    "سيمستوديو_وركفلو_يكسيكوتيون_نتيجة": "simstudio.WorkflowExecutionResult",
    "سيمستوديو_وساج_ليميتس": "simstudio.UsageLimits",
}

OPPULENCE_PAPERLESS_SDK_CONSTS = {
}

IMPORT_MODULES = ['simstudio']
IMPORT_CHECK = r"(?<![\w.])(?:simstudio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPPULENCE_PAPERLESS_SDK_HELP = [
    "# oppulence_paperless_sdk - مكتبة simstudio للغة APL",
]

_OPPULENCE_PAPERLESS_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oppulence_paperless_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPPULENCE_PAPERLESS_SDK_CONSTS:
        return OPPULENCE_PAPERLESS_SDK_CONSTS[word]
    if word in OPPULENCE_PAPERLESS_SDK_FUNCS:
        return OPPULENCE_PAPERLESS_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPPULENCE_PAPERLESS_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPPULENCE_PAPERLESS_SDK_TOKEN.sub(_oppulence_paperless_sdk_replace, text)
