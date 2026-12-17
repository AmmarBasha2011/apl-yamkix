"""مولّد تلقائياً — مكتبة yamkix لـ APL.

مكتبة yamkix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yamkix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAMKIX_FUNCS = {
    "يامكيكس_إعداد_إنشاء_يامكيكس_إعداد_فروم_تيبير_ارجس": "yamkix.config.create_yamkix_config_from_typer_args",
    "يامكيكس_إعداد_برينت_يامكيكس_إعداد": "yamkix.config.print_yamkix_config",
    "يامكيكس_إعداد_جلب_إعداد_فروم_ارجس": "yamkix.config.get_config_from_args",
    "يامكيكس_إعداد_جلب_افتراضي_يامكيكس_إعداد": "yamkix.config.get_default_yamkix_config",
    "يامكيكس_إعداد_جلب_افتراضي_يامكيكس_ينبوت_اوتبوت_إعداد": "yamkix.config.get_default_yamkix_input_output_config",
    "يامكيكس_إعداد_جلب_سباسيس_قبل_كومينت_فروم_ارجس": "yamkix.config.get_spaces_before_comment_from_args",
    "يامكيكس_إعداد_جلب_يامكيكس_إعداد_فروم_افتراضي": "yamkix.config.get_yamkix_config_from_default",
    "يامكيكس_إعداد_جلب_ينبوت_اوتبوت_إعداد_فروم_ارجس": "yamkix.config.get_input_output_config_from_args",
    "يامكيكس_إعداد_ريس_ينبوت_اوتبوت_وارنينج_يف_نيديد": "yamkix.config.raise_input_output_warning_if_needed",
    "يامكيكس_إعداد_ريس_ينفورك_بلوك_ستيل_وارنينج_يف_نيديد": "yamkix.config.raise_enforce_block_style_warning_if_needed",
    "يامكيكس_إعداد_ريس_ينفورك_داوبل_كوتيس_وارنينج_يف_نيديد": "yamkix.config.raise_enforce_double_quotes_warning_if_needed",
    "يامكيكس_إعداد_يامكيكس_إعداد": "yamkix.config.YamkixConfig",
    "يامكيكس_إعداد_يامكيكس_ينبوت_اوتبوت_إعداد": "yamkix.config.YamkixInputOutputConfig",
    "يامكيكس_ارجس_أضف_يامكيكس_خيارات_إلى_بارسير": "yamkix.args.add_yamkix_options_to_parser",
    "يامكيكس_ارجس_جلب_وفيريد_ور_افتراضي": "yamkix.args.get_override_or_default",
    "يامكيكس_كومينتس_اليجن_كومينتس": "yamkix.comments.align_comments",
    "يامكيكس_كومينتس_بروسيس_سينجل_كومينت": "yamkix.comments.process_single_comment",
    "يامكيكس_كومينتس_بروسيس_كومينتس": "yamkix.comments.process_comments",
    "يامكيكس_كومينتس_بروسيس_كومينتس_فور_تسلسل": "yamkix.comments.process_comments_for_seq",
    "يامكيكس_كومينتس_بروسيس_كومينتس_فور_طبّق": "yamkix.comments.process_comments_for_map",
    "يامكيكس_كومينتس_فيكس_فور_يسوي_29": "yamkix.comments.fix_for_issue29",
    "يامكيكس_كومينتس_يامكيكس_أضف_يول_كومينت": "yamkix.comments.yamkix_add_eol_comment",
    "يامكيكس_هيلبيرس_جلب_كوستوم_ثيم": "yamkix.helpers.get_custom_theme",
    "يامكيكس_هيلبيرس_جلب_يامكيكس_فيرسيون": "yamkix.helpers.get_yamkix_version",
    "يامكيكس_هيلبيرس_ستريب_تريلينج_سباسيس": "yamkix.helpers.strip_trailing_spaces",
    "يامكيكس_هيلبيرس_ستريب_ليدينج_داوبل_سباك": "yamkix.helpers.strip_leading_double_space",
    "يامكيكس_هيلبيرس_ستريب_ليدينج_داوبل_سباك_اند_تريلينج_سباسيس": "yamkix.helpers.strip_leading_double_space_and_trailing_spaces",
    "يامكيكس_هيلبيرس_كونفيرت_سينجل_إلى_داوبل_كوتيس": "yamkix.helpers.convert_single_to_double_quotes",
    "يامكيكس_هيلبيرس_كونفيرت_فلو_إلى_بلوك_ستيل": "yamkix.helpers.convert_flow_to_block_style",
    "يامكيكس_هيلبيرس_نص_هل_كومينت": "yamkix.helpers.string_is_comment",
    "يامكيكس_يامكيكس_راوند_تريب_اند_فورمات": "yamkix.yamkix.round_trip_and_format",
    "يامكيكس_يامكيكس_ملف_بروسيسينج_نتيجة": "yamkix.yamkix.FileProcessingResult",
    "يامكيكس_يامكيكس_يامكيكس_فرّغ_كل": "yamkix.yamkix.yamkix_dump_all",
    "يامكيكس_يامكيكس_يامكيكس_فرّغ_واحد": "yamkix.yamkix.yamkix_dump_one",
    "يامكيكس_يامل_وريتير_جلب_وبينيوناتيد_يامل_وريتير": "yamkix.yaml_writer.get_opinionated_yaml_writer",
    "يامكيكس_يرورس_ينفاليد_تيب_قيمة_خطأ": "yamkix.errors.InvalidTypValueError",
    "يامكيكس_يرورس_ينفاليد_يامل_كونتينت_خطأ": "yamkix.errors.InvalidYamlContentError",
}

YAMKIX_CONSTS = {
    "يامكيكس_إعداد_STDIN_ديسبلي_NAME": "yamkix.config.STDIN_DISPLAY_NAME",
    "يامكيكس_إعداد_افتراضي_LINE_WIDTH": "yamkix.config.DEFAULT_LINE_WIDTH",
    "يامكيكس_إعداد_ستداوت_ديسبلي_NAME": "yamkix.config.STDOUT_DISPLAY_NAME",
    "يامكيكس_يامل_وريتير_وبينيوناتيد_تسلسل_VALUE": "yamkix.yaml_writer.OPINIONATED_SEQUENCE_VALUE",
    "يامكيكس_يامل_وريتير_وبينيوناتيد_مابينج_VALUE": "yamkix.yaml_writer.OPINIONATED_MAPPING_VALUE",
    "يامكيكس_يامل_وريتير_وبينيوناتيد_وفسيت_VALUE": "yamkix.yaml_writer.OPINIONATED_OFFSET_VALUE",
}

IMPORT_MODULES = ['yamkix', 'yamkix.args', 'yamkix.comments', 'yamkix.config', 'yamkix.errors', 'yamkix.helpers', 'yamkix.yamkix', 'yamkix.yaml_writer']
IMPORT_CHECK = r"(?<![\w.])(?:yamkix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAMKIX_HELP = [
    "# yamkix - مكتبة yamkix للغة APL",
]

_YAMKIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yamkix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAMKIX_CONSTS:
        return YAMKIX_CONSTS[word]
    if word in YAMKIX_FUNCS:
        return YAMKIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAMKIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAMKIX_TOKEN.sub(_yamkix_replace, text)
