"""مولّد تلقائياً — مكتبة ag_ui_a2ui_toolkit لـ APL.

مكتبة ag_ui_a2ui_toolkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ag_ui_a2ui_toolkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AG_UI_A2UI_TOOLKIT_FUNCS = {
    "اج_وي_ا_2_وي_تولكيت_A_2_UI_تول_بارامس": "ag_ui_a2ui_toolkit.A2UIToolParams",
    "اج_وي_ا_2_وي_تولكيت_A_2_UI_جويديلينيس": "ag_ui_a2ui_toolkit.A2UIGuidelines",
    "اج_وي_ا_2_وي_تولكيت_إنشاء_سورفاك": "ag_ui_a2ui_toolkit.create_surface",
    "اج_وي_ا_2_وي_تولكيت_اسيمبل_وبس": "ag_ui_a2ui_toolkit.assemble_ops",
    "اج_وي_ا_2_وي_تولكيت_بريبار_ا_2_وي_ريكويست": "ag_ui_a2ui_toolkit.prepare_a2ui_request",
    "اج_وي_ا_2_وي_تولكيت_بريباريد_A_2_UI_ريكويست": "ag_ui_a2ui_toolkit.PreparedA2UIRequest",
    "اج_وي_ا_2_وي_تولكيت_بريور_سورفاك": "ag_ui_a2ui_toolkit.PriorSurface",
    "اج_وي_ا_2_وي_تولكيت_بويلد_ا_2_وي_ينفيلوب": "ag_ui_a2ui_toolkit.build_a2ui_envelope",
    "اج_وي_ا_2_وي_تولكيت_بويلد_سوباجينت_برومبت": "ag_ui_a2ui_toolkit.build_subagent_prompt",
    "اج_وي_ا_2_وي_تولكيت_بويلد_كونتيكست_برومبت": "ag_ui_a2ui_toolkit.build_context_prompt",
    "اج_وي_ا_2_وي_تولكيت_جد_بريور_سورفاك": "ag_ui_a2ui_toolkit.find_prior_surface",
    "اج_وي_ا_2_وي_تولكيت_حدّث_بيانات_موديل": "ag_ui_a2ui_toolkit.update_data_model",
    "اج_وي_ا_2_وي_تولكيت_حدّث_كومبونينتس": "ag_ui_a2ui_toolkit.update_components",
    "اج_وي_ا_2_وي_تولكيت_ريسولف_ا_2_وي_تول_بارامس": "ag_ui_a2ui_toolkit.resolve_a2ui_tool_params",
    "اج_وي_ا_2_وي_تولكيت_ريسولف_ا_2_وي_كاتالوج": "ag_ui_a2ui_toolkit.resolve_a2ui_catalog",
    "اج_وي_ا_2_وي_تولكيت_ريسولفيد_A_2_UI_تول_بارامس": "ag_ui_a2ui_toolkit.ResolvedA2UIToolParams",
    "اج_وي_ا_2_وي_تولكيت_ريكوفيري_A_2_UI_جينيراتيون_خطأ": "ag_ui_a2ui_toolkit.recovery.A2UIGenerationError",
    "اج_وي_ا_2_وي_تولكيت_ريكوفيري_اوجمينت_برومبت_ويث_فاليداتيون_يرورس": "ag_ui_a2ui_toolkit.recovery.augment_prompt_with_validation_errors",
    "اج_وي_ا_2_وي_تولكيت_ريكوفيري_شغّل_ا_2_وي_جينيراتيون_ويث_ريكوفيري": "ag_ui_a2ui_toolkit.recovery.run_a2ui_generation_with_recovery",
    "اج_وي_ا_2_وي_تولكيت_ريكوفيري_فورمات_فاليداتيون_يرورس": "ag_ui_a2ui_toolkit.recovery.format_validation_errors",
    "اج_وي_ا_2_وي_تولكيت_فاليدات_فاليدات_ا_2_وي_كومبونينتس": "ag_ui_a2ui_toolkit.validate.validate_a2ui_components",
    "اج_وي_ا_2_وي_تولكيت_قسّم_ا_2_وي_ستشيما_كونتيكست": "ag_ui_a2ui_toolkit.split_a2ui_schema_context",
    "اج_وي_ا_2_وي_تولكيت_وراب_اس_وبيراتيونس_ينفيلوب": "ag_ui_a2ui_toolkit.wrap_as_operations_envelope",
    "اج_وي_ا_2_وي_تولكيت_وراب_خطأ_ينفيلوب": "ag_ui_a2ui_toolkit.wrap_error_envelope",
    "اج_وي_ا_2_وي_تولكيت_يديت_كونتيكست": "ag_ui_a2ui_toolkit.EditContext",
}

AG_UI_A2UI_TOOLKIT_CONSTS = {
    "اج_وي_ا_2_وي_تولكيت_A2UI_ريكوفيري_اكتيفيتي_TYPE": "ag_ui_a2ui_toolkit.A2UI_RECOVERY_ACTIVITY_TYPE",
    "اج_وي_ا_2_وي_تولكيت_A2UI_ستشيما_كونتيكست_ديسكريبتيون": "ag_ui_a2ui_toolkit.A2UI_SCHEMA_CONTEXT_DESCRIPTION",
    "اج_وي_ا_2_وي_تولكيت_A2UI_وبيراتيونس_KEY": "ag_ui_a2ui_toolkit.A2UI_OPERATIONS_KEY",
    "اج_وي_ا_2_وي_تولكيت_BASIC_كاتالوج_ID": "ag_ui_a2ui_toolkit.BASIC_CATALOG_ID",
    "اج_وي_ا_2_وي_تولكيت_MAX_A2UI_محاولات": "ag_ui_a2ui_toolkit.MAX_A2UI_ATTEMPTS",
    "اج_وي_ا_2_وي_تولكيت_افتراضي_جينيراتيون_جويديلينيس": "ag_ui_a2ui_toolkit.DEFAULT_GENERATION_GUIDELINES",
    "اج_وي_ا_2_وي_تولكيت_افتراضي_ديسيجن_جويديلينيس": "ag_ui_a2ui_toolkit.DEFAULT_DESIGN_GUIDELINES",
    "اج_وي_ا_2_وي_تولكيت_افتراضي_سورفاك_ID": "ag_ui_a2ui_toolkit.DEFAULT_SURFACE_ID",
    "اج_وي_ا_2_وي_تولكيت_جينيرات_A2UI_TOOL_NAME": "ag_ui_a2ui_toolkit.GENERATE_A2UI_TOOL_NAME",
    "اج_وي_ا_2_وي_تولكيت_جينيرات_A2UI_TOOL_ديسكريبتيون": "ag_ui_a2ui_toolkit.GENERATE_A2UI_TOOL_DESCRIPTION",
    "اج_وي_ا_2_وي_تولكيت_ريكوفيري_A2UI_ريكوفيري_اكتيفيتي_TYPE": "ag_ui_a2ui_toolkit.recovery.A2UI_RECOVERY_ACTIVITY_TYPE",
    "اج_وي_ا_2_وي_تولكيت_ريكوفيري_MAX_A2UI_محاولات": "ag_ui_a2ui_toolkit.recovery.MAX_A2UI_ATTEMPTS",
}

IMPORT_MODULES = ['ag_ui_a2ui_toolkit', 'ag_ui_a2ui_toolkit.recovery', 'ag_ui_a2ui_toolkit.validate']
IMPORT_CHECK = r"(?<![\w.])(?:ag_ui_a2ui_toolkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AG_UI_A2UI_TOOLKIT_HELP = [
    "# ag_ui_a2ui_toolkit - مكتبة ag_ui_a2ui_toolkit للغة APL",
]

_AG_UI_A2UI_TOOLKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ag_ui_a2ui_toolkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AG_UI_A2UI_TOOLKIT_CONSTS:
        return AG_UI_A2UI_TOOLKIT_CONSTS[word]
    if word in AG_UI_A2UI_TOOLKIT_FUNCS:
        return AG_UI_A2UI_TOOLKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AG_UI_A2UI_TOOLKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AG_UI_A2UI_TOOLKIT_TOKEN.sub(_ag_ui_a2ui_toolkit_replace, text)
