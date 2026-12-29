Last updated: 2026-12-08

# مكتبة elasticquery_dsl_py للغة APL

مكتبة elasticquerydsl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `elasticquerydsl`.

## التثبيت

```
عمار مكتبة تحميل elasticquery_dsl_py
```

أو من داخل مشروعك:

```apl
استورد elasticquerydsl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `elasticquerydsl`، فلازم تكون متسطبة:

```
pip install elasticquery-dsl-py
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 62، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يلاستيكويريدسل_أساس_DSL_كويري` | `elasticquerydsl.base.DSLQuery` | دالة |
| `يلاستيكويريدسل_أساس_DSL_كويري_إلى_كويري` | `elasticquerydsl.base.DSLQuery.to_query` | دالة |
| `يلاستيكويريدسل_أساس_لوجيكال_DSL` | `elasticquerydsl.base.LogicalDSL` | دالة |
| `يلاستيكويريدسل_أساس_لوجيكال_DSL_إلى_كويري` | `elasticquerydsl.base.LogicalDSL.to_query` | دالة |
| `يلاستيكويريدسل_أساس_منطقي_شاولد` | `elasticquerydsl.base.BoolShould` | دالة |
| `يلاستيكويريدسل_أساس_منطقي_صفّي` | `elasticquerydsl.base.BoolFilter` | دالة |
| `يلاستيكويريدسل_أساس_منطقي_كويري` | `elasticquerydsl.base.BoolQuery` | دالة |
| `يلاستيكويريدسل_أساس_منطقي_موست` | `elasticquerydsl.base.BoolMust` | دالة |
| `يلاستيكويريدسل_أساس_منطقي_موست_نوت` | `elasticquerydsl.base.BoolMustNot` | دالة |
| `يلاستيكويريدسل_سكور_ديكي_فونكتيون` | `elasticquerydsl.score.DecayFunction` | دالة |
| `يلاستيكويريدسل_سكور_ديكي_فونكتيون_إلى_كويري` | `elasticquerydsl.score.DecayFunction.to_query` | دالة |
| `يلاستيكويريدسل_سكور_سكريبت_سكور_فونكتيون` | `elasticquerydsl.score.ScriptScoreFunction` | دالة |
| `يلاستيكويريدسل_سكور_سكريبت_سكور_فونكتيون_إلى_كويري` | `elasticquerydsl.score.ScriptScoreFunction.to_query` | دالة |
| `يلاستيكويريدسل_سكور_سكور_فونكتيون` | `elasticquerydsl.score.ScoreFunction` | دالة |
| `يلاستيكويريدسل_سكور_سكور_فونكتيون_إلى_كويري` | `elasticquerydsl.score.ScoreFunction.to_query` | دالة |
| `يلاستيكويريدسل_سكور_عشوائي_سكور_فونكتيون` | `elasticquerydsl.score.RandomScoreFunction` | دالة |
| `يلاستيكويريدسل_سكور_عشوائي_سكور_فونكتيون_إلى_كويري` | `elasticquerydsl.score.RandomScoreFunction.to_query` | دالة |
| `يلاستيكويريدسل_سكور_فونكتيون_سكور_كويري` | `elasticquerydsl.score.FunctionScoreQuery` | دالة |
| `يلاستيكويريدسل_سكور_فونكتيون_سكور_كويري_إلى_كويري` | `elasticquerydsl.score.FunctionScoreQuery.to_query` | دالة |
| `يلاستيكويريدسل_سكور_فيلد_قيمة_عامل_فونكتيون` | `elasticquerydsl.score.FieldValueFactorFunction` | دالة |
| `يلاستيكويريدسل_سكور_فيلد_قيمة_عامل_فونكتيون_إلى_كويري` | `elasticquerydsl.score.FieldValueFactorFunction.to_query` | دالة |
| `يلاستيكويريدسل_سكور_كونستانت_سكور_كويري` | `elasticquerydsl.score.ConstantScoreQuery` | دالة |
| `يلاستيكويريدسل_سكور_كونستانت_سكور_كويري_إلى_كويري` | `elasticquerydsl.score.ConstantScoreQuery.to_query` | دالة |
| `يلاستيكويريدسل_سكور_ويغت_فونكتيون` | `elasticquerydsl.score.WeightFunction` | دالة |
| `يلاستيكويريدسل_سكور_ويغت_فونكتيون_إلى_كويري` | `elasticquerydsl.score.WeightFunction.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_تيرم_كويري` | `elasticquerydsl.filter.TermQuery` | دالة |
| `يلاستيكويريدسل_صفّي_تيرم_كويري_إلى_كويري` | `elasticquerydsl.filter.TermQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_تيرمس_ضبط_كويري` | `elasticquerydsl.filter.TermsSetQuery` | دالة |
| `يلاستيكويريدسل_صفّي_تيرمس_ضبط_كويري_إلى_كويري` | `elasticquerydsl.filter.TermsSetQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_تيرمس_كويري` | `elasticquerydsl.filter.TermsQuery` | دالة |
| `يلاستيكويريدسل_صفّي_تيرمس_كويري_إلى_كويري` | `elasticquerydsl.filter.TermsQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_جيو_ديستانك_كويري` | `elasticquerydsl.filter.GeoDistanceQuery` | دالة |
| `يلاستيكويريدسل_صفّي_جيو_ديستانك_كويري_إلى_كويري` | `elasticquerydsl.filter.GeoDistanceQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_سكريبت_كويري` | `elasticquerydsl.filter.ScriptQuery` | دالة |
| `يلاستيكويريدسل_صفّي_سكريبت_كويري_إلى_كويري` | `elasticquerydsl.filter.ScriptQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_صفّي_DSL` | `elasticquerydsl.filter.FilterDSL` | دالة |
| `يلاستيكويريدسل_صفّي_طابق_كل_كويري` | `elasticquerydsl.filter.MatchAllQuery` | دالة |
| `يلاستيكويريدسل_صفّي_طابق_كل_كويري_إلى_كويري` | `elasticquerydsl.filter.MatchAllQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_طابق_كويري` | `elasticquerydsl.filter.MatchQuery` | دالة |
| `يلاستيكويريدسل_صفّي_طابق_كويري_إلى_كويري` | `elasticquerydsl.filter.MatchQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_طابق_لاشيء_كويري` | `elasticquerydsl.filter.MatchNoneQuery` | دالة |
| `يلاستيكويريدسل_صفّي_طابق_لاشيء_كويري_إلى_كويري` | `elasticquerydsl.filter.MatchNoneQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_فوزي_كويري` | `elasticquerydsl.filter.FuzzyQuery` | دالة |
| `يلاستيكويريدسل_صفّي_فوزي_كويري_إلى_كويري` | `elasticquerydsl.filter.FuzzyQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_كويري_نص_كويري` | `elasticquerydsl.filter.QueryStringQuery` | دالة |
| `يلاستيكويريدسل_صفّي_كويري_نص_كويري_إلى_كويري` | `elasticquerydsl.filter.QueryStringQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_مدى_كويري` | `elasticquerydsl.filter.RangeQuery` | دالة |
| `يلاستيكويريدسل_صفّي_مدى_كويري_إلى_كويري` | `elasticquerydsl.filter.RangeQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_مولتي_طابق_كويري` | `elasticquerydsl.filter.MultiMatchQuery` | دالة |
| `يلاستيكويريدسل_صفّي_مولتي_طابق_كويري_إلى_كويري` | `elasticquerydsl.filter.MultiMatchQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_نيستيد_كويري` | `elasticquerydsl.filter.NestedQuery` | دالة |
| `يلاستيكويريدسل_صفّي_نيستيد_كويري_إلى_كويري` | `elasticquerydsl.filter.NestedQuery.to_query` | دالة |
| `يلاستيكويريدسل_صفّي_يكسيستس_كويري` | `elasticquerydsl.filter.ExistsQuery` | دالة |
| `يلاستيكويريدسل_صفّي_يكسيستس_كويري_إلى_كويري` | `elasticquerydsl.filter.ExistsQuery.to_query` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_شاولد_كويري` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_should_query` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_صفّي_كويري` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_filter_query` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_موست_كويري` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_must_query` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_أضف_موست_نوت_كويري` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.add_must_not_query` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_بويلد` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.build` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_ضبط_اسم` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.set_name` | دالة |
| `يلاستيكويريدسل_وتيلس_بولدسلبويلدير_بولين_DSL_بويلدير_ضبط_بوست` | `elasticquerydsl.utils.booldslbuilder.BooleanDSLBuilder.set_boost` | دالة |
