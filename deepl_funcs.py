"""مولّد تلقائياً — مكتبة deepl لـ APL.

مكتبة deepl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية deepl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEEPL_FUNCS = {
    "ديبل_ابي_بيانات_اب_معلومات": "deepl.api_data.AppInfo",
    "ديبل_ابي_بيانات_ادمين_وساج_بريكدون": "deepl.api_data.AdminUsageBreakdown",
    "ديبل_ابي_بيانات_ادمين_وساج_بريكدون_فروم_جسون": "deepl.api_data.AdminUsageBreakdown.from_json",
    "ديبل_ابي_بيانات_ادمين_وساج_جمّع_حسب": "deepl.api_data.AdminUsageGroupBy",
    "ديبل_ابي_بيانات_ادمين_وساج_ريبورت": "deepl.api_data.AdminUsageReport",
    "ديبل_ابي_بيانات_ادمين_وساج_ريبورت_فروم_جسون": "deepl.api_data.AdminUsageReport.from_json",
    "ديبل_ابي_بيانات_اكتب_نتيجة": "deepl.api_data.WriteResult",
    "ديبل_ابي_بيانات_بارس_وبتيونال_تيميستامب": "deepl.api_data.parse_optional_timestamp",
    "ديبل_ابي_بيانات_تاج_هاندلينج_فيرسيون": "deepl.api_data.TagHandlingVersion",
    "ديبل_ابي_بيانات_تاج_هاندلينج_نمط": "deepl.api_data.TagHandlingMode",
    "ديبل_ابي_بيانات_ترجمة_ميموري_تارجيت_سيجمينت": "deepl.api_data.TranslationMemoryTargetSegment",
    "ديبل_ابي_بيانات_ترجمة_ميموري_تارجيت_سيجمينت_فروم_جسون": "deepl.api_data.TranslationMemoryTargetSegment.from_json",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب": "deepl.api_data.TranslationMemoryJob",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_ستاتوس": "deepl.api_data.TranslationMemoryJobStatus",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_فروم_جسون": "deepl.api_data.TranslationMemoryJob.from_json",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_نتيجة": "deepl.api_data.TranslationMemoryJobResult",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_نتيجة_فروم_جسون": "deepl.api_data.TranslationMemoryJobResult.from_json",
    "ديبل_ابي_بيانات_ترجمة_ميموري_سيجمينت": "deepl.api_data.TranslationMemorySegment",
    "ديبل_ابي_بيانات_ترجمة_ميموري_سيجمينت_فروم_جسون": "deepl.api_data.TranslationMemorySegment.from_json",
    "ديبل_ابي_بيانات_ترجمة_ميموري_سيجمينتس": "deepl.api_data.TranslationMemorySegments",
    "ديبل_ابي_بيانات_ترجمة_ميموري_سيجمينتس_فروم_جسون": "deepl.api_data.TranslationMemorySegments.from_json",
    "ديبل_ابي_بيانات_ترجمة_ميموري_معلومات": "deepl.api_data.TranslationMemoryInfo",
    "ديبل_ابي_بيانات_ترجمة_ميموري_معلومات_فروم_جسون": "deepl.api_data.TranslationMemoryInfo.from_json",
    "ديبل_ابي_بيانات_ترجمة_ميموري_يكسبورت": "deepl.api_data.TranslationMemoryExport",
    "ديبل_ابي_بيانات_ترجمة_ميموري_يكسبورت_فروم_جسون": "deepl.api_data.TranslationMemoryExport.from_json",
    "ديبل_ابي_بيانات_ترجمة_ميموري_يمبورت": "deepl.api_data.TranslationMemoryImport",
    "ديبل_ابي_بيانات_ترجمة_ميموري_يمبورت_فروم_جسون": "deepl.api_data.TranslationMemoryImport.from_json",
    "ديبل_ابي_بيانات_جلوساري_لانجواج_زوج": "deepl.api_data.GlossaryLanguagePair",
    "ديبل_ابي_بيانات_جلوساري_معلومات": "deepl.api_data.GlossaryInfo",
    "ديبل_ابي_بيانات_جلوساري_معلومات_فروم_جسون": "deepl.api_data.GlossaryInfo.from_json",
    "ديبل_ابي_بيانات_دوكومينت_ستاتوس": "deepl.api_data.DocumentStatus",
    "ديبل_ابي_بيانات_دوكومينت_هاندل": "deepl.api_data.DocumentHandle",
    "ديبل_ابي_بيانات_ديفيلوبير_مفتاح": "deepl.api_data.DeveloperKey",
    "ديبل_ابي_بيانات_ديفيلوبير_مفتاح_فروم_جسون": "deepl.api_data.DeveloperKey.from_json",
    "ديبل_ابي_بيانات_ديفيلوبير_مفتاح_وساج_ليميتس": "deepl.api_data.DeveloperKeyUsageLimits",
    "ديبل_ابي_بيانات_ديفيلوبير_مفتاح_وساج_ليميتس_حدّث": "deepl.api_data.DeveloperKeyUsageLimitsUpdate",
    "ديبل_ابي_بيانات_ديفيلوبير_مفتاح_وساج_ليميتس_فروم_جسون": "deepl.api_data.DeveloperKeyUsageLimits.from_json",
    "ديبل_ابي_بيانات_ريساورك_فيتور": "deepl.api_data.ResourceFeature",
    "ديبل_ابي_بيانات_ريساورك_فيتور_فروم_جسون": "deepl.api_data.ResourceFeature.from_json",
    "ديبل_ابي_بيانات_سبوكين_تيرمس": "deepl.api_data.SpokenTerms",
    "ديبل_ابي_بيانات_سبوكين_تيرمس_فروم_جسون": "deepl.api_data.SpokenTerms.from_json",
    "ديبل_ابي_بيانات_سبوكين_تيرمس_قائمة": "deepl.api_data.SpokenTermsList",
    "ديبل_ابي_بيانات_سبوكين_تيرمس_قائمة_فروم_جسون": "deepl.api_data.SpokenTermsList.from_json",
    "ديبل_ابي_بيانات_سبوكين_تيرمس_ينتريس": "deepl.api_data.SpokenTermsEntries",
    "ديبل_ابي_بيانات_سبوكين_تيرمس_ينتريس_إلى_جسون": "deepl.api_data.SpokenTermsEntries.to_json",
    "ديبل_ابي_بيانات_سبوكين_تيرمس_ينتريس_فروم_جسون": "deepl.api_data.SpokenTermsEntries.from_json",
    "ديبل_ابي_بيانات_ستيل_بروفيل": "deepl.api_data.StyleProfile",
    "ديبل_ابي_بيانات_ستيل_بروفيل_فروم_جسون": "deepl.api_data.StyleProfile.from_json",
    "ديبل_ابي_بيانات_ستيل_رول_معلومات": "deepl.api_data.StyleRuleInfo",
    "ديبل_ابي_بيانات_ستيل_رول_معلومات_فروم_جسون": "deepl.api_data.StyleRuleInfo.from_json",
    "ديبل_ابي_بيانات_فورماليتي": "deepl.api_data.Formality",
    "ديبل_ابي_بيانات_قسّم_سينتينسيس": "deepl.api_data.SplitSentences",
    "ديبل_ابي_بيانات_كوستوم_تاج_وساج": "deepl.api_data.CustomTagUsage",
    "ديبل_ابي_بيانات_كوستوم_تاج_وساج_اجريجات_حسب": "deepl.api_data.CustomTagUsageAggregateBy",
    "ديبل_ابي_بيانات_كوستوم_تاج_وساج_بريكدون": "deepl.api_data.CustomTagUsageBreakdown",
    "ديبل_ابي_بيانات_كوستوم_تاج_وساج_بريكدون_فروم_جسون": "deepl.api_data.CustomTagUsageBreakdown.from_json",
    "ديبل_ابي_بيانات_كوستوم_تاج_وساج_ريبورت": "deepl.api_data.CustomTagUsageReport",
    "ديبل_ابي_بيانات_كوستوم_تاج_وساج_ريبورت_فروم_جسون": "deepl.api_data.CustomTagUsageReport.from_json",
    "ديبل_ابي_بيانات_كوستوم_تاج_وساج_فروم_جسون": "deepl.api_data.CustomTagUsage.from_json",
    "ديبل_ابي_بيانات_كوستوم_ينستروكتيون": "deepl.api_data.CustomInstruction",
    "ديبل_ابي_بيانات_كوستوم_ينستروكتيون_فروم_جسون": "deepl.api_data.CustomInstruction.from_json",
    "ديبل_ابي_بيانات_لانجواج": "deepl.api_data.Language",
    "ديبل_ابي_بيانات_لانجواج_احذف_ريجيونال_فاريانت": "deepl.api_data.Language.remove_regional_variant",
    "ديبل_ابي_بيانات_لانجواج_تضمين": "deepl.api_data.LanguageInclude",
    "ديبل_ابي_بيانات_لانجواج_ريساورك": "deepl.api_data.LanguageResource",
    "ديبل_ابي_بيانات_لانجواج_ريساورك_اسم": "deepl.api_data.LanguageResourceName",
    "ديبل_ابي_بيانات_لانجواج_ريساورك_سوبورتس": "deepl.api_data.LanguageResource.supports",
    "ديبل_ابي_بيانات_لانجواج_ريساورك_فروم_جسون": "deepl.api_data.LanguageResource.from_json",
    "ديبل_ابي_بيانات_لانجواج_سوبورت": "deepl.api_data.LanguageSupport",
    "ديبل_ابي_بيانات_لانجواج_سوبورت_سوبورتس": "deepl.api_data.LanguageSupport.supports",
    "ديبل_ابي_بيانات_لانجواج_سوبورت_فروم_جسون": "deepl.api_data.LanguageSupport.from_json",
    "ديبل_ابي_بيانات_لانجواج_فيتور": "deepl.api_data.LanguageFeature",
    "ديبل_ابي_بيانات_لانجواج_فيتور_فروم_جسون": "deepl.api_data.LanguageFeature.from_json",
    "ديبل_ابي_بيانات_مفتاح_وساج": "deepl.api_data.KeyUsage",
    "ديبل_ابي_بيانات_مفتاح_وساج_فروم_جسون": "deepl.api_data.KeyUsage.from_json",
    "ديبل_ابي_بيانات_موديل_نوع": "deepl.api_data.ModelType",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_ديكتيوناري_معلومات": "deepl.api_data.MultilingualGlossaryDictionaryInfo",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_ديكتيوناري_معلومات_إلى_جسون": "deepl.api_data.MultilingualGlossaryDictionaryInfo.to_json",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_ديكتيوناري_معلومات_فروم_جسون": "deepl.api_data.MultilingualGlossaryDictionaryInfo.from_json",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_ديكتيوناري_ينتريس": "deepl.api_data.MultilingualGlossaryDictionaryEntries",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_ديكتيوناري_ينتريس_إلى_جسون": "deepl.api_data.MultilingualGlossaryDictionaryEntries.to_json",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_ديكتيوناري_ينتريس_فروم_جسون": "deepl.api_data.MultilingualGlossaryDictionaryEntries.from_json",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_معلومات": "deepl.api_data.MultilingualGlossaryInfo",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_معلومات_إلى_جسون": "deepl.api_data.MultilingualGlossaryInfo.to_json",
    "ديبل_ابي_بيانات_مولتيلينجوال_جلوساري_معلومات_فروم_جسون": "deepl.api_data.MultilingualGlossaryInfo.from_json",
    "ديبل_ابي_بيانات_نص_نتيجة": "deepl.api_data.TextResult",
    "ديبل_ابي_بيانات_وريتينج_تون": "deepl.api_data.WritingTone",
    "ديبل_ابي_بيانات_وريتينج_ستيل": "deepl.api_data.WritingStyle",
    "ديبل_ابي_بيانات_وساج": "deepl.api_data.Usage",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت": "deepl.admin_client.DeepLAdminClient",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت_إنشاء_ديفيلوبير_مفتاح": "deepl.admin_client.DeepLAdminClient.create_developer_key",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت_جلب_كوستوم_تاج_وساج_اناليتيكس": "deepl.admin_client.DeepLAdminClient.get_custom_tag_usage_analytics",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت_جلب_وساج_اناليتيكس": "deepl.admin_client.DeepLAdminClient.get_usage_analytics",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت_رينام_ديفيلوبير_مفتاح": "deepl.admin_client.DeepLAdminClient.rename_developer_key",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت_ضبط_ديفيلوبير_مفتاح_وساج_ليميتس": "deepl.admin_client.DeepLAdminClient.set_developer_key_usage_limits",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت_عطّل_ديفيلوبير_مفتاح": "deepl.admin_client.DeepLAdminClient.deactivate_developer_key",
    "ديبل_ادمين_كلينت_ديب_L_ادمين_كلينت_قائمة_ديفيلوبير_مفاتيح": "deepl.admin_client.DeepLAdminClient.list_developer_keys",
    "ديبل_ديبل_كلينت_ديب_L_كلينت": "deepl.deepl_client.DeepLClient",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_ترجمة_ميموري_يكسبورت": "deepl.deepl_client.DeepLClient.create_translation_memory_export",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_ترجمة_ميموري_يمبورت": "deepl.deepl_client.DeepLClient.create_translation_memory_import",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_جلوساري": "deepl.deepl_client.DeepLClient.create_glossary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_جلوساري_فروم_كسف": "deepl.deepl_client.DeepLClient.create_glossary_from_csv",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_سبوكين_تيرمس": "deepl.deepl_client.DeepLClient.create_spoken_terms",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_ستيل_بروفيل": "deepl.deepl_client.DeepLClient.create_style_profile",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_ستيل_رول": "deepl.deepl_client.DeepLClient.create_style_rule",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_ستيل_رول_كوستوم_ينستروكتيون": "deepl.deepl_client.DeepLClient.create_style_rule_custom_instruction",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_مولتيلينجوال_جلوساري": "deepl.deepl_client.DeepLClient.create_multilingual_glossary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_إنشاء_مولتيلينجوال_جلوساري_فروم_كسف": "deepl.deepl_client.DeepLClient.create_multilingual_glossary_from_csv",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_ترجمة_ميموري": "deepl.deepl_client.DeepLClient.delete_translation_memory",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_جلوساري": "deepl.deepl_client.DeepLClient.delete_glossary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_سبوكين_تيرمس": "deepl.deepl_client.DeepLClient.delete_spoken_terms",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_سبوكين_تيرمس_قائمة": "deepl.deepl_client.DeepLClient.delete_spoken_terms_list",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_ستيل_بروفيل": "deepl.deepl_client.DeepLClient.delete_style_profile",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_ستيل_رول": "deepl.deepl_client.DeepLClient.delete_style_rule",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_ستيل_رول_كوستوم_ينستروكتيون": "deepl.deepl_client.DeepLClient.delete_style_rule_custom_instruction",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_مولتيلينجوال_جلوساري": "deepl.deepl_client.DeepLClient.delete_multilingual_glossary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_احذف_مولتيلينجوال_جلوساري_ديكتيوناري": "deepl.deepl_client.DeepLClient.delete_multilingual_glossary_dictionary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_انتظار_ونتيل_ترجمة_ميموري_جوب_دون": "deepl.deepl_client.DeepLClient.wait_until_translation_memory_job_done",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ترانسلات_دوكومينت": "deepl.deepl_client.DeepLClient.translate_document",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ترانسلات_دوكومينت_انتظار_ونتيل_دون": "deepl.deepl_client.DeepLClient.translate_document_wait_until_done",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ترانسلات_دوكومينت_جلب_ستاتوس": "deepl.deepl_client.DeepLClient.translate_document_get_status",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ترانسلات_دوكومينت_دونلود": "deepl.deepl_client.DeepLClient.translate_document_download",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ترانسلات_دوكومينت_فروم_فيليباث": "deepl.deepl_client.DeepLClient.translate_document_from_filepath",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ترانسلات_دوكومينت_وبلود": "deepl.deepl_client.DeepLClient.translate_document_upload",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ترانسلات_نص": "deepl.deepl_client.DeepLClient.translate_text",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_تارجيت_لانجواجيس": "deepl.deepl_client.DeepLClient.get_target_languages",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_ترجمة_ميموري": "deepl.deepl_client.DeepLClient.get_translation_memory",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_ترجمة_ميموري_جوب": "deepl.deepl_client.DeepLClient.get_translation_memory_job",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_جلوساري": "deepl.deepl_client.DeepLClient.get_glossary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_جلوساري_لانجواجيس": "deepl.deepl_client.DeepLClient.get_glossary_languages",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_جلوساري_ينتريس": "deepl.deepl_client.DeepLClient.get_glossary_entries",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_ساورك_لانجواجيس": "deepl.deepl_client.DeepLClient.get_source_languages",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_سبوكين_تيرمس": "deepl.deepl_client.DeepLClient.get_spoken_terms",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_سبوكين_تيرمس_ينتريس": "deepl.deepl_client.DeepLClient.get_spoken_terms_entries",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_ستيل_بروفيل": "deepl.deepl_client.DeepLClient.get_style_profile",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_ستيل_رول": "deepl.deepl_client.DeepLClient.get_style_rule",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_ستيل_رول_كوستوم_ينستروكتيون": "deepl.deepl_client.DeepLClient.get_style_rule_custom_instruction",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_كل_ستيل_روليس": "deepl.deepl_client.DeepLClient.get_all_style_rules",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_لانجواج_ريساورسيس": "deepl.deepl_client.DeepLClient.get_language_resources",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_لانجواجيس_فور_ريساورك": "deepl.deepl_client.DeepLClient.get_languages_for_resource",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_مولتيلينجوال_جلوساري": "deepl.deepl_client.DeepLClient.get_multilingual_glossary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_مولتيلينجوال_جلوساري_ديكتيوناري_ينتريس": "deepl.deepl_client.DeepLClient.get_multilingual_glossary_dictionary_entries",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_جلب_وساج": "deepl.deepl_client.DeepLClient.get_usage",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_سبوكين_تيرمس": "deepl.deepl_client.DeepLClient.update_spoken_terms",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_ستيل_بروفيل": "deepl.deepl_client.DeepLClient.update_style_profile",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_ستيل_رول_اسم": "deepl.deepl_client.DeepLClient.update_style_rule_name",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_ستيل_رول_كوستوم_ينستروكتيون": "deepl.deepl_client.DeepLClient.update_style_rule_custom_instruction",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_ستيل_رول_كونفيجوريد_روليس": "deepl.deepl_client.DeepLClient.update_style_rule_configured_rules",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_مولتيلينجوال_جلوساري": "deepl.deepl_client.DeepLClient.update_multilingual_glossary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_مولتيلينجوال_جلوساري_اسم": "deepl.deepl_client.DeepLClient.update_multilingual_glossary_name",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_مولتيلينجوال_جلوساري_ديكتيوناري": "deepl.deepl_client.DeepLClient.update_multilingual_glossary_dictionary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_حدّث_مولتيلينجوال_جلوساري_ديكتيوناري_فروم_كسف": "deepl.deepl_client.DeepLClient.update_multilingual_glossary_dictionary_from_csv",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_دونلود_ترجمة_ميموري_يكسبورت": "deepl.deepl_client.DeepLClient.download_translation_memory_export",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ريبلاك_سبوكين_تيرمس_قائمة": "deepl.deepl_client.DeepLClient.replace_spoken_terms_list",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ريبلاك_مولتيلينجوال_جلوساري_ديكتيوناري": "deepl.deepl_client.DeepLClient.replace_multilingual_glossary_dictionary",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ريبلاك_مولتيلينجوال_جلوساري_ديكتيوناري_فروم_كسف": "deepl.deepl_client.DeepLClient.replace_multilingual_glossary_dictionary_from_csv",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_ريفراس_نص": "deepl.deepl_client.DeepLClient.rephrase_text",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_قائمة_ترجمة_ميموري_سيجمينتس": "deepl.deepl_client.DeepLClient.list_translation_memory_segments",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_قائمة_ترجمة_ميموريس": "deepl.deepl_client.DeepLClient.list_translation_memories",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_قائمة_جلوساريس": "deepl.deepl_client.DeepLClient.list_glossaries",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_قائمة_سبوكين_تيرمس": "deepl.deepl_client.DeepLClient.list_spoken_terms",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_قائمة_ستيل_بروفيليس": "deepl.deepl_client.DeepLClient.list_style_profiles",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_قائمة_مولتيلينجوال_جلوساريس": "deepl.deepl_client.DeepLClient.list_multilingual_glossaries",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_كوريكت_نص": "deepl.deepl_client.DeepLClient.correct_text",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_وبلود_ترجمة_ميموري_ملف": "deepl.deepl_client.DeepLClient.upload_translation_memory_file",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_يكسبورت_ترجمة_ميموري_إلى_فيليباث": "deepl.deepl_client.DeepLClient.export_translation_memory_to_filepath",
    "ديبل_ديبل_كلينت_ديب_L_كلينت_يمبورت_ترجمة_ميموري_فروم_فيليباث": "deepl.deepl_client.DeepLClient.import_translation_memory_from_filepath",
    "ديبل_وتيل_بارس_تيميستامب": "deepl.util.parse_timestamp",
    "ديبل_وتيل_جلب_صحيح_ساف": "deepl.util.get_int_safe",
    "ديبل_وتيل_جلب_عشري_ساف": "deepl.util.get_float_safe",
    "ديبل_وتيل_سجل_ديبوج": "deepl.util.log_debug",
    "ديبل_وتيل_سجل_معلومات": "deepl.util.log_info",
    "ديبل_وتيل_فاليدات_جلوساري_تيرم": "deepl.util.validate_glossary_term",
    "ديبل_وتيل_كونفيرت_تسف_إلى_قاموس": "deepl.util.convert_tsv_to_dict",
    "ديبل_وتيل_كونفيرت_قاموس_إلى_تسف": "deepl.util.convert_dict_to_tsv",
    "ديبل_وتيل_كونفيرت_كسف_إلى_قاموس": "deepl.util.convert_csv_to_dict",
    "ديبل_وتيل_هل_فري_اكاونت_اوث_مفتاح": "deepl.util.is_free_account_auth_key",
    "ديبل_وتيل_ينكود_كويري": "deepl.util.encode_query",
    "ديبل_يكسيبتيونس_اوثوريزاتيون_استثناء": "deepl.exceptions.AuthorizationException",
    "ديبل_يكسيبتيونس_ترجمة_ميموري_جوب_استثناء": "deepl.exceptions.TranslationMemoryJobException",
    "ديبل_يكسيبتيونس_تو_كثير_ريكويستس_استثناء": "deepl.exceptions.TooManyRequestsException",
    "ديبل_يكسيبتيونس_دوكومينت_ترجمة_استثناء": "deepl.exceptions.DocumentTranslationException",
    "ديبل_يكسيبتيونس_دوكومينت_نوت_ريدي_استثناء": "deepl.exceptions.DocumentNotReadyException",
    "ديبل_يكسيبتيونس_ديب_L_استثناء": "deepl.exceptions.DeepLException",
    "ديبل_يكسيبتيونس_كوتا_يكسيديد_استثناء": "deepl.exceptions.QuotaExceededException",
    "ديبل_يكسيبتيونس_كونيكتيون_استثناء": "deepl.exceptions.ConnectionException",
    "ديبل_يكسيبتيونس_نوت_فاوند_استثناء": "deepl.exceptions.NotFoundException",
}

DEEPL_CONSTS = {
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_ستاتوس_اويتينج_INPUT": "deepl.api_data.TranslationMemoryJobStatus.AWAITING_INPUT",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_ستاتوس_بروسيسينج": "deepl.api_data.TranslationMemoryJobStatus.PROCESSING",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_ستاتوس_فيليد": "deepl.api_data.TranslationMemoryJobStatus.FAILED",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_ستاتوس_كومبليتيد": "deepl.api_data.TranslationMemoryJobStatus.COMPLETED",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_ستاتوس_منتهي": "deepl.api_data.TranslationMemoryJobStatus.EXPIRED",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_نتيجة_ستاتوس_اويتينج_INPUT": "deepl.api_data.TranslationMemoryJobResult.STATUS_AWAITING_INPUT",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_نتيجة_ستاتوس_بروسيسينج": "deepl.api_data.TranslationMemoryJobResult.STATUS_PROCESSING",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_نتيجة_ستاتوس_فيليد": "deepl.api_data.TranslationMemoryJobResult.STATUS_FAILED",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_نتيجة_ستاتوس_كومبليتيد": "deepl.api_data.TranslationMemoryJobResult.STATUS_COMPLETED",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_نتيجة_ستاتوس_منتهي": "deepl.api_data.TranslationMemoryJobResult.STATUS_EXPIRED",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_وبيراتيون_يكسبورت": "deepl.api_data.TranslationMemoryJob.OPERATION_EXPORT",
    "ديبل_ابي_بيانات_ترجمة_ميموري_جوب_وبيراتيون_يمبورت": "deepl.api_data.TranslationMemoryJob.OPERATION_IMPORT",
    "ديبل_فيرسيون_فيرسيون": "deepl.version.VERSION",
}

IMPORT_MODULES = ['deepl', 'deepl.admin_client', 'deepl.api_data', 'deepl.deepl_client', 'deepl.exceptions', 'deepl.util', 'deepl.version']
IMPORT_CHECK = r"(?<![\w.])(?:deepl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEEPL_HELP = [
    "# deepl - مكتبة deepl للغة APL",
]

_DEEPL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _deepl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEEPL_CONSTS:
        return DEEPL_CONSTS[word]
    if word in DEEPL_FUNCS:
        return DEEPL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEEPL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEEPL_TOKEN.sub(_deepl_replace, text)
