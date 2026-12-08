"""مولّد تلقائياً — مكتبة yaml_where لـ APL.

مكتبة yaml_where للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yaml_where، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAML_WHERE_FUNCS = {
    "يامل_وهير_مدى_بوسيتيون": "yaml_where.range.Position",
    "يامل_وهير_مدى_مدى": "yaml_where.range.Range",
    "يامل_وهير_مدى_مدى_بيجينينج": "yaml_where.range.Range.beginning",
    "يامل_وهير_مدى_مدى_فروم_أجزاء": "yaml_where.range.Range.from_parts",
    "يامل_وهير_مدى_مدى_فروم_نود": "yaml_where.range.Range.from_node",
    "يامل_وهير_مسار_YAML_مسار_كومبونينت": "yaml_where.path.YAMLPathComponent",
    "يامل_وهير_مسار_YAML_مسار_كومبونينت_قيمة": "yaml_where.path.YAMLPathComponent.value",
    "يامل_وهير_مسار_عنصر": "yaml_where.path.Item",
    "يامل_وهير_مسار_عنصر_قيمة": "yaml_where.path.Item.value",
    "يامل_وهير_مسار_فهرس": "yaml_where.path.Index",
    "يامل_وهير_مسار_فهرس_قيمة": "yaml_where.path.Index.value",
    "يامل_وهير_مسار_قيمة": "yaml_where.path.Value",
    "يامل_وهير_مسار_مفتاح": "yaml_where.path.Key",
    "يامل_وهير_يامل_وهير_YAML_وهير": "yaml_where.yaml_where.YAMLWhere",
    "يامل_وهير_يامل_وهير_YAML_وهير_تسلسل": "yaml_where.yaml_where.YAMLWhereSequence",
    "يامل_وهير_يامل_وهير_YAML_وهير_تسلسل_جلب_مدى": "yaml_where.yaml_where.YAMLWhereSequence.get_range",
    "يامل_وهير_يامل_وهير_YAML_وهير_جلب_مدى": "yaml_where.yaml_where.YAMLWhere.get_range",
    "يامل_وهير_يامل_وهير_YAML_وهير_جلب_مسار": "yaml_where.yaml_where.YAMLWhere.get_path",
    "يامل_وهير_يامل_وهير_YAML_وهير_سكالار": "yaml_where.yaml_where.YAMLWhereScalar",
    "يامل_وهير_يامل_وهير_YAML_وهير_سكالار_جلب_مدى": "yaml_where.yaml_where.YAMLWhereScalar.get_range",
    "يامل_وهير_يامل_وهير_YAML_وهير_فروم_نص": "yaml_where.yaml_where.YAMLWhere.from_string",
    "يامل_وهير_يامل_وهير_YAML_وهير_مابينج": "yaml_where.yaml_where.YAMLWhereMapping",
    "يامل_وهير_يامل_وهير_YAML_وهير_مابينج_جلب_مدى": "yaml_where.yaml_where.YAMLWhereMapping.get_range",
    "يامل_وهير_يامل_وهير_YAML_وهير_نول": "yaml_where.yaml_where.YAMLWhereNull",
    "يامل_وهير_يامل_وهير_YAML_وهير_نول_جلب_مدى": "yaml_where.yaml_where.YAMLWhereNull.get_range",
    "يامل_وهير_يكسيبتيونس_YAML_وهير_استثناء": "yaml_where.exceptions.YAMLWhereException",
    "يامل_وهير_يكسيبتيونس_ميسينج_مفتاح_خطأ": "yaml_where.exceptions.MissingKeyError",
    "يامل_وهير_يكسيبتيونس_نو_سوتش_مسار_خطأ": "yaml_where.exceptions.NoSuchPathError",
    "يامل_وهير_يكسيبتيونس_ونديفينيد_اكسيس_خطأ": "yaml_where.exceptions.UndefinedAccessError",
    "يامل_وهير_يكسيبتيونس_ونسوبورتيد_نود_نوع_خطأ": "yaml_where.exceptions.UnsupportedNodeTypeError",
}

YAML_WHERE_CONSTS = {
}

IMPORT_MODULES = ['yaml_where', 'yaml_where.exceptions', 'yaml_where.path', 'yaml_where.range', 'yaml_where.yaml_where']
IMPORT_CHECK = r"(?<![\w.])(?:yaml_where)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAML_WHERE_HELP = [
    "# yaml_where - مكتبة yaml_where للغة APL",
]

_YAML_WHERE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yaml_where_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAML_WHERE_CONSTS:
        return YAML_WHERE_CONSTS[word]
    if word in YAML_WHERE_FUNCS:
        return YAML_WHERE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAML_WHERE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAML_WHERE_TOKEN.sub(_yaml_where_replace, text)
