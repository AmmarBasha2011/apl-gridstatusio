"""مولّد تلقائياً — مكتبة gridstatusio لـ APL.

مكتبة gridstatusio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gridstatusio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRIDSTATUSIO_FUNCS = {
    "جريدستاتوسيو_جس_كلينت_جريد_ستاتوس_كلينت": "gridstatusio.gs_client.GridStatusClient",
    "جريدستاتوسيو_جس_كلينت_جريد_ستاتوس_كلينت_جلب": "gridstatusio.gs_client.GridStatusClient.get",
    "جريدستاتوسيو_جس_كلينت_جريد_ستاتوس_كلينت_جلب_ابي_وساج": "gridstatusio.gs_client.GridStatusClient.get_api_usage",
    "جريدستاتوسيو_جس_كلينت_جريد_ستاتوس_كلينت_جلب_داتاسيت": "gridstatusio.gs_client.GridStatusClient.get_dataset",
    "جريدستاتوسيو_جس_كلينت_جريد_ستاتوس_كلينت_جلب_داتاسيت_ميتاداتا": "gridstatusio.gs_client.GridStatusClient.get_dataset_metadata",
    "جريدستاتوسيو_جس_كلينت_جريد_ستاتوس_كلينت_جلب_ديلي_بيك_ريبورت": "gridstatusio.gs_client.GridStatusClient.get_daily_peak_report",
    "جريدستاتوسيو_جس_كلينت_جريد_ستاتوس_كلينت_قائمة_داتاسيتس": "gridstatusio.gs_client.GridStatusClient.list_datasets",
    "جريدستاتوسيو_جس_كلينت_داتاسيت_كولومن": "gridstatusio.gs_client.DatasetColumn",
    "جريدستاتوسيو_جس_كلينت_داتاسيت_ميتاداتا": "gridstatusio.gs_client.DatasetMetadata",
    "جريدستاتوسيو_جس_كلينت_ريتورن_فورمات": "gridstatusio.gs_client.ReturnFormat",
    "جريدستاتوسيو_فيرسيون_تشيك_فور_حدّث": "gridstatusio.version.check_for_update",
    "جريدستاتوسيو_فيرسيون_جلب_لاتيست_فيرسيون": "gridstatusio.version.get_latest_version",
    "جريدستاتوسيو_فيرسيون_فيرسيون_هل_هيغير": "gridstatusio.version.version_is_higher",
    "جريدستاتوسيو_وتيلس_سيتوب_جسيو_لوجير": "gridstatusio.utils.setup_gsio_logger",
    "جريدستاتوسيو_وتيلس_سيلينك_ديبريكاتيون_وارنينجس": "gridstatusio.utils.silence_deprecation_warnings",
    "جريدستاتوسيو_وتيلس_هاندل_تاريخ": "gridstatusio.utils.handle_date",
}

GRIDSTATUSIO_CONSTS = {
    "جريدستاتوسيو_جس_كلينت_ريتورن_فورمات_بانداس": "gridstatusio.gs_client.ReturnFormat.PANDAS",
    "جريدستاتوسيو_جس_كلينت_ريتورن_فورمات_بولارس": "gridstatusio.gs_client.ReturnFormat.POLARS",
    "جريدستاتوسيو_جس_كلينت_ريتورن_فورمات_بيثون": "gridstatusio.gs_client.ReturnFormat.PYTHON",
}

IMPORT_MODULES = ['gridstatusio', 'gridstatusio.gs_client', 'gridstatusio.utils', 'gridstatusio.version']
IMPORT_CHECK = r"(?<![\w.])(?:gridstatusio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRIDSTATUSIO_HELP = [
    "# gridstatusio - مكتبة gridstatusio للغة APL",
]

_GRIDSTATUSIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gridstatusio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRIDSTATUSIO_CONSTS:
        return GRIDSTATUSIO_CONSTS[word]
    if word in GRIDSTATUSIO_FUNCS:
        return GRIDSTATUSIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRIDSTATUSIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRIDSTATUSIO_TOKEN.sub(_gridstatusio_replace, text)
