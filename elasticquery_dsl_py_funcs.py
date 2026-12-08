"""مولّد تلقائياً — مكتبة elasticquery_dsl_py لـ APL.

مكتبة elasticquerydsl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية elasticquerydsl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ELASTICQUERY_DSL_PY_FUNCS = {
    "يلاستيكويريدسل_أساس_DSL_كويري": "elasticquerydsl.base.DSLQuery",
    "يلاستيكويريدسل_أساس_DSL_كويري_إلى_كويري": "elasticquerydsl.base.DSLQuery.to_query",
    "يلاستيكويريدسل_أساس_لوجيكال_DSL": "elasticquerydsl.base.LogicalDSL",
    "يلاستيكويريدسل_أساس_لوجيكال_DSL_إلى_كويري": "elasticquerydsl.base.LogicalDSL.to_query",
    "يلاستيكويريدسل_أساس_منطقي_شاولد": "elasticquerydsl.base.BoolShould",
    "يلاستيكويريدسل_أساس_منطقي_صفّي": "elasticquerydsl.base.BoolFilter",
    "يلاستيكويريدسل_أساس_منطقي_كويري": "elasticquerydsl.base.BoolQuery",
    "يلاستيكويريدسل_أساس_منطقي_موست": "elasticquerydsl.base.BoolMust",
    "يلاستيكويريدسل_أساس_منطقي_موست_نوت": "elasticquerydsl.base.BoolMustNot",
    "يلاستيكويريدسل_سكور_ديكي_فونكتيون": "elasticquerydsl.score.DecayFunction",
    "يلاستيكويريدسل_سكور_ديكي_فونكتيون_إلى_كويري": "elasticquerydsl.score.DecayFunction.to_query",
    "يلاستيكويريدسل_سكور_سكريبت_سكور_فونكتيون": "elasticquerydsl.score.ScriptScoreFunction",
    "يلاستيكويريدسل_سكور_سكريبت_سكور_فونكتيون_إلى_كويري": "elasticquerydsl.score.ScriptScoreFunction.to_query",
    "يلاستيكويريدسل_سكور_سكور_فونكتيون": "elasticquerydsl.score.ScoreFunction",
    "يلاستيكويريدسل_سكور_سكور_فونكتيون_إلى_كويري": "elasticquerydsl.score.ScoreFunction.to_query",
    "يلاستيكويريدسل_سكور_عشوائي_سكور_فونكتيون": "elasticquerydsl.score.RandomScoreFunction",
    "يلاستيكويريدسل_سكور_عشوائي_سكور_فونكتيون_إلى_كويري": "elasticquerydsl.score.RandomScoreFunction.to_query",
    "يلاستيكويريدسل_سكور_فونكتيون_سكور_كويري": "elasticquerydsl.score.FunctionScoreQuery",
    "يلاستيكويريدسل_سكور_فونكتيون_سكور_كويري_إلى_كويري": "elasticquerydsl.score.FunctionScoreQuery.to_query",
    "يلاستيكويريدسل_سكور_فيلد_قيمة_عامل_فونكتيون": "elasticquerydsl.score.FieldValueFactorFunction",
    "يلاستيكويريدسل_سكور_فيلد_قيمة_عامل_فونكتيون_إلى_كويري": "elasticquerydsl.score.FieldValueFactorFunction.to_query",
    "يلاستيكويريدسل_سكور_كونستانت_سكور_كويري": "elasticquerydsl.score.ConstantScoreQuery",
    "يلاستيكويريدسل_سكور_كونستانت_سكور_كويري_إلى_كويري": "elasticquerydsl.score.ConstantScoreQuery.to_query",
    "يلاستيكويريدسل_سكور_ويغت_فونكتيون": "elasticquerydsl.score.WeightFunction",
    "يلاستيكويريدسل_سكور_ويغت_فونكتيون_إلى_كويري": "elasticquerydsl.score.WeightFunction.to_query",
    "يلاستيكويريدسل_صفّي_تيرم_كويري": "elasticquerydsl.filter.TermQuery",
    "يلاستيكويريدسل_صفّي_تيرم_كويري_إلى_كويري": "elasticquerydsl.filter.TermQuery.to_query",
    "يلاستيكويريدسل_صفّي_تيرمس_ضبط_كويري": "elasticquerydsl.filter.TermsSetQuery",
    "يلاستيكويريدسل_صفّي_تيرمس_ضبط_كويري_إلى_كويري": "elasticquerydsl.filter.TermsSetQuery.to_query",
    "يلاستيكويريدسل_صفّي_تيرمس_كويري": "elasticquerydsl.filter.TermsQuery",
    "يلاستيكويريدسل_صفّي_تيرمس_كويري_إلى_كويري": "elasticquerydsl.filter.TermsQuery.to_query",
    "يلاستيكويريدسل_صفّي_جيو_ديستانك_كويري": "elasticquerydsl.filter.GeoDistanceQuery",
    "يلاستيكويريدسل_صفّي_جيو_ديستانك_كويري_إلى_كويري": "elasticquerydsl.filter.GeoDistanceQuery.to_query",
    "يلاستيكويريدسل_صفّي_سكريبت_كويري": "elasticquerydsl.filter.ScriptQuery",
    "يلاستيكويريدسل_صفّي_سكريبت_كويري_إلى_كويري": "elasticquerydsl.filter.ScriptQuery.to_query",
    "يلاستيكويريدسل_صفّي_صفّي_DSL": "elasticquerydsl.filter.FilterDSL",
    "يلاستيكويريدسل_صفّي_طابق_كل_كويري": "elasticquerydsl.filter.MatchAllQuery",
    "يلاستيكويريدسل_صفّي_طابق_كل_كويري_إلى_كويري": "elasticquerydsl.filter.MatchAllQuery.to_query",
    "يلاستيكويريدسل_صفّي_طابق_كويري": "elasticquerydsl.filter.MatchQuery",
    "يلاستيكويريدسل_صفّي_طابق_كويري_إلى_كويري": "elasticquerydsl.filter.MatchQuery.to_query",
    "يلاستيكويريدسل_صفّي_طابق_لاشيء_كويري": "elasticquerydsl.filter.MatchNoneQuery",
    "يلاستيكويريدسل_صفّي_طابق_لاشيء_كويري_إلى_كويري": "elasticquerydsl.filter.MatchNoneQuery.to_query",
    "يلاستيكويريدسل_صفّي_فوزي_كويري": "elasticquerydsl.filter.FuzzyQuery",
    "يلاستيكويريدسل_صفّي_فوزي_كويري_إلى_كويري": "elasticquerydsl.filter.FuzzyQuery.to_query",
    "يلاستيكويريدسل_صفّي_كويري_نص_كويري": "elasticquerydsl.filter.QueryStringQuery",
    "يلاستيكويريدسل_صفّي_كويري_نص_كويري_إلى_كويري": "elasticquerydsl.filter.QueryStringQuery.to_query",
    "يلاستيكويريدسل_صفّي_مدى_كويري": "elasticquerydsl.filter.RangeQuery",
    "يلاستيكويريدسل_صفّي_مدى_كويري_إلى_كويري": "elasticquerydsl.filter.RangeQuery.to_query",
    "يلاستيكويريدسل_صفّي_مولتي_طابق_كويري": "elasticquerydsl.filter.MultiMatchQuery",
    "يلاستيكويريدسل_صفّي_مولتي_طابق_كويري_إلى_كويري": "elasticquerydsl.filter.MultiMatchQuery.to_query",
    "يلاستيكويريدسل_صفّي_نيستيد_كويري": "elasticquerydsl.filter.NestedQuery",
    "يلاستيكويريدسل_صفّي_نيستيد_كويري_إلى_كويري": "elasticquerydsl.filter.NestedQuery.to_query",
    "يلاستيكويريدسل_صفّي_يكسيستس_كويري": "elasticquerydsl.filter.ExistsQuery",
    "يلاستيكويريدسل_صفّي_يكسيستس_كويري_إلى_كويري": "elasticquerydsl.filter.ExistsQuery.to_query",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_شاولد_كويري": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_should_query",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_صفّي_كويري": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_filter_query",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_موست_كويري": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_must_query",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_موست_نوت_كويري": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_must_not_query",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_بويلد": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.build",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_ضبط_اسم": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.set_name",
    "يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_ضبط_بوست": "elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.set_boost",
}

ELASTICQUERY_DSL_PY_CONSTS = {
}

IMPORT_MODULES = ['elasticquerydsl', 'elasticquerydsl.base', 'elasticquerydsl.filter', 'elasticquerydsl.score', 'elasticquerydsl.utils.booldslbuilder']
IMPORT_CHECK = r"(?<![\w.])(?:elasticquerydsl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ELASTICQUERY_DSL_PY_HELP = [
    "# elasticquery_dsl_py - مكتبة elasticquerydsl للغة APL",
]

_ELASTICQUERY_DSL_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _elasticquery_dsl_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ELASTICQUERY_DSL_PY_CONSTS:
        return ELASTICQUERY_DSL_PY_CONSTS[word]
    if word in ELASTICQUERY_DSL_PY_FUNCS:
        return ELASTICQUERY_DSL_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ELASTICQUERY_DSL_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ELASTICQUERY_DSL_PY_TOKEN.sub(_elasticquery_dsl_py_replace, text)
