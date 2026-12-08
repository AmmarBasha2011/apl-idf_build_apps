"""مولّد تلقائياً — مكتبة idf_build_apps لـ APL.

مكتبة idf_build_apps للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية idf_build_apps، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IDF_BUILD_APPS_FUNCS = {
    "يدف_بويلد_ابس_اب_C_ماك_اب": "idf_build_apps.app.CMakeApp",
    "يدف_بويلد_ابس_اب_C_ماك_اب_موديل_بوست_ينيت": "idf_build_apps.app.CMakeApp.model_post_init",
    "يدف_بويلد_ابس_اب_C_ماك_اب_هل_اب": "idf_build_apps.app.CMakeApp.is_app",
    "يدف_بويلد_ابس_اب_اب": "idf_build_apps.app.App",
    "يدف_بويلد_ابس_اب_اب_إلى_جسون": "idf_build_apps.app.App.to_json",
    "يدف_بويلد_ابس_اب_اب_اكتب_حجم_جسون": "idf_build_apps.app.App.write_size_json",
    "يدف_بويلد_ابس_اب_اب_بويلد": "idf_build_apps.app.App.build",
    "يدف_بويلد_ابس_اب_اب_تشيك_شاولد_بويلد": "idf_build_apps.app.App.check_should_build",
    "يدف_بويلد_ابس_اب_اب_تشيك_شاولد_تيست": "idf_build_apps.app.App.check_should_test",
    "يدف_بويلد_ابس_اب_اب_ديسيرياليزير": "idf_build_apps.app.AppDeserializer",
    "يدف_بويلد_ابس_اب_اب_ديسيرياليزير_فروم_جسون": "idf_build_apps.app.AppDeserializer.from_json",
    "يدف_بويلد_ابس_اب_اب_ديسيرياليزير_فروم_جسون_قائمة": "idf_build_apps.app.AppDeserializer.from_json_list",
    "يدف_بويلد_ابس_اب_اب_ريكورد_بويلد_دوراتيون": "idf_build_apps.app.App.record_build_duration",
    "يدف_بويلد_ابس_اب_اب_فروم_انوثير": "idf_build_apps.app.App.from_another",
    "يدف_بويلد_ابس_اب_اب_موديل_بوست_ينيت": "idf_build_apps.app.App.model_post_init",
    "يدف_بويلد_ابس_اب_اب_هل_اب": "idf_build_apps.app.App.is_app",
    "يدف_بويلد_ابس_اب_اب_هل_خطأ_ور_وارنينج": "idf_build_apps.app.App.is_error_or_warning",
    "يدف_بويلد_ابس_اب_اب_هل_موديفيد": "idf_build_apps.app.App.is_modified",
    "يدف_بويلد_ابس_اب_ماك_اب": "idf_build_apps.app.MakeApp",
    "يدف_بويلد_ابس_اب_ماك_اب_موديل_بوست_ينيت": "idf_build_apps.app.MakeApp.model_post_init",
    "يدف_بويلد_ابس_اب_ماك_اب_هل_اب": "idf_build_apps.app.MakeApp.is_app",
    "يدف_بويلد_ابس_ارجس_أساس_ارجومينتس": "idf_build_apps.args.BaseArguments",
    "يدف_بويلد_ابس_ارجس_أساس_ارجومينتس_سيتينجس_كوستوميس_ساورسيس": "idf_build_apps.args.BaseArguments.settings_customise_sources",
    "يدف_بويلد_ابس_ارجس_أساس_ارجومينتس_يكسباند_فيلد_فارس": "idf_build_apps.args.BaseArguments.expand_field_vars",
    "يدف_بويلد_ابس_ارجس_أضف_ارجس_إلى_بارسير": "idf_build_apps.args.add_args_to_parser",
    "يدف_بويلد_ابس_ارجس_أضف_ارجس_إلى_وبج_دوك_اس_بارامس": "idf_build_apps.args.add_args_to_obj_doc_as_params",
    "يدف_بويلد_ابس_ارجس_ابلي_إعداد_ملف": "idf_build_apps.args.apply_config_file",
    "يدف_بويلد_ابس_ارجس_بويلد_ارجومينتس": "idf_build_apps.args.BuildArguments",
    "يدف_بويلد_ابس_ارجس_بويلد_ارجومينتس_موديل_بوست_ينيت": "idf_build_apps.args.BuildArguments.model_post_init",
    "يدف_بويلد_ابس_ارجس_جد_ارجومينتس": "idf_build_apps.args.FindArguments",
    "يدف_بويلد_ابس_ارجس_جد_ارجومينتس_موديل_بوست_ينيت": "idf_build_apps.args.FindArguments.model_post_init",
    "يدف_بويلد_ابس_ارجس_جد_بويلد_ارجومينتس": "idf_build_apps.args.FindBuildArguments",
    "يدف_بويلد_ابس_ارجس_جد_بويلد_ارجومينتس_موديل_بوست_ينيت": "idf_build_apps.args.FindBuildArguments.model_post_init",
    "يدف_بويلد_ابس_ارجس_جلب_كلي_خيار": "idf_build_apps.args.get_cli_option",
    "يدف_بويلد_ابس_ارجس_جلوبال_ارجومينتس": "idf_build_apps.args.GlobalArguments",
    "يدف_بويلد_ابس_ارجس_جلوبال_ارجومينتس_موديل_بوست_ينيت": "idf_build_apps.args.GlobalArguments.model_post_init",
    "يدف_بويلد_ابس_ارجس_ديبيندينسي_دريفين_بويلد_ارجومينتس": "idf_build_apps.args.DependencyDrivenBuildArguments",
    "يدف_بويلد_ابس_ارجس_ديبيندينسي_دريفين_بويلد_ارجومينتس_موديل_بوست_ينيت": "idf_build_apps.args.DependencyDrivenBuildArguments.model_post_init",
    "يدف_بويلد_ابس_ارجس_فرّغ_مانيفيست_شا_ارجومينتس": "idf_build_apps.args.DumpManifestShaArguments",
    "يدف_بويلد_ابس_ارجس_فرّغ_مانيفيست_شا_ارجومينتس_موديل_بوست_ينيت": "idf_build_apps.args.DumpManifestShaArguments.model_post_init",
    "يدف_بويلد_ابس_ارجس_كلي_خيار": "idf_build_apps.args.CliOption",
    "يدف_بويلد_ابس_ارجس_يكسباند_فارس": "idf_build_apps.args.expand_vars",
    "يدف_بويلد_ابس_اوتوكومبليتيونس_ألحق_إلى_ملف": "idf_build_apps.autocompletions.append_to_file",
    "يدف_بويلد_ابس_اوتوكومبليتيونس_فعّل_كومبليتيونس": "idf_build_apps.autocompletions.activate_completions",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_ريبورت": "idf_build_apps.junit.report.TestReport",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_ريبورت_إنشاء_تيست_ريبورت": "idf_build_apps.junit.report.TestReport.create_test_report",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_سويت": "idf_build_apps.junit.report.TestSuite",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_سويت_أضف_تيست_كاس": "idf_build_apps.junit.report.TestSuite.add_test_case",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_سويت_إلى_كسمل_يليم": "idf_build_apps.junit.report.TestSuite.to_xml_elem",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_كاس": "idf_build_apps.junit.report.TestCase",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_كاس_إلى_كسمل_يليم": "idf_build_apps.junit.report.TestCase.to_xml_elem",
    "يدف_بويلد_ابس_جونيت_ريبورت_تيست_كاس_فروم_اب": "idf_build_apps.junit.report.TestCase.from_app",
    "يدف_بويلد_ابس_جونيت_وتيلس_جلب_بروسيسور_اسم": "idf_build_apps.junit.utils.get_processor_name",
    "يدف_بويلد_ابس_جونيت_وتيلس_جلب_حجم": "idf_build_apps.junit.utils.get_size",
    "يدف_بويلد_ابس_جونيت_وتيلس_جلب_سيس_معلومات": "idf_build_apps.junit.utils.get_sys_info",
    "يدف_بويلد_ابس_سجل_جلب_ريتش_سجل_هاندلير": "idf_build_apps.log.get_rich_log_handler",
    "يدف_بويلد_ابس_سجل_سيتوب_تسجيل": "idf_build_apps.log.setup_logging",
    "يدف_بويلد_ابس_سيسيون_ارجس_سيسيون_ارجس": "idf_build_apps.session_args.SessionArgs",
    "يدف_بويلد_ابس_سيسيون_ارجس_سيسيون_ارجس_ضبط": "idf_build_apps.session_args.SessionArgs.set",
    "يدف_بويلد_ابس_سيسيون_ارجس_سيسيون_ارجس_كلين": "idf_build_apps.session_args.SessionArgs.clean",
    "يدف_بويلد_ابس_فيندورس_بيدانتيك_ساورسيس_بيبروجيكت_تومل_إعداد_سيتينجس_ساورك": "idf_build_apps.vendors.pydantic_sources.PyprojectTomlConfigSettingsSource",
    "يدف_بويلد_ابس_فيندورس_بيدانتيك_ساورسيس_تومل_إعداد_سيتينجس_ساورك": "idf_build_apps.vendors.pydantic_sources.TomlConfigSettingsSource",
    "يدف_بويلد_ابس_فيندير_جد_اب_كونفيجس": "idf_build_apps.finder.find_app_configs",
    "يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس": "idf_build_apps.constants.BuildStatus",
    "يدف_بويلد_ابس_مانيفيست_فولدير_رول_اتر": "idf_build_apps.manifest.folder_rule_attr",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_افتراضي_رول": "idf_build_apps.manifest.manifest.DefaultRule",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_ريسيت_افتراضي_بويلد_تارجيتس": "idf_build_apps.manifest.manifest.reset_default_build_targets",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_سويتش_كلاوس": "idf_build_apps.manifest.manifest.SwitchClause",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_سويتش_كلاوس_جلب_قيمة": "idf_build_apps.manifest.manifest.SwitchClause.get_value",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_فولدير_رول": "idf_build_apps.manifest.manifest.FolderRule",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_فولدير_رول_ينابل_بويلد_تارجيتس": "idf_build_apps.manifest.manifest.FolderRule.enable_build_targets",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_فولدير_رول_ينابل_تيست_تارجيتس": "idf_build_apps.manifest.manifest.FolderRule.enable_test_targets",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست": "idf_build_apps.manifest.manifest.Manifest",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ديبيندس_فيليباتيرنس": "idf_build_apps.manifest.manifest.Manifest.depends_filepatterns",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ديبيندس_كومبونينتس": "idf_build_apps.manifest.manifest.Manifest.depends_components",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ديف_شا_ويث_فيليباث": "idf_build_apps.manifest.manifest.Manifest.diff_sha_with_filepath",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_فروم_فيليس": "idf_build_apps.manifest.manifest.Manifest.from_files",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_فروم_ملف": "idf_build_apps.manifest.manifest.Manifest.from_file",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_فرّغ_شا_قيم": "idf_build_apps.manifest.manifest.Manifest.dump_sha_values",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_موست_سويتابل_رول": "idf_build_apps.manifest.manifest.Manifest.most_suitable_rule",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ينابل_بويلد_تارجيتس": "idf_build_apps.manifest.manifest.Manifest.enable_build_targets",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ينابل_تيست_تارجيتس": "idf_build_apps.manifest.manifest.Manifest.enable_test_targets",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_يف_كلاوس": "idf_build_apps.manifest.manifest.IfClause",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_يف_كلاوس_جلب_قيمة": "idf_build_apps.manifest.manifest.IfClause.get_value",
    "يدف_بويلد_ابس_مين_بويلد_ابس": "idf_build_apps.main.build_apps",
    "يدف_بويلد_ابس_مين_جد_ابس": "idf_build_apps.main.find_apps",
    "يدف_بويلد_ابس_مين_جسون_إلى_اب": "idf_build_apps.main.json_to_app",
    "يدف_بويلد_ابس_مين_جسون_قائمة_فيليس_إلى_ابس": "idf_build_apps.main.json_list_files_to_apps",
    "يدف_بويلد_ابس_مين_جلب_بارسير": "idf_build_apps.main.get_parser",
    "يدف_بويلد_ابس_مين_مين": "idf_build_apps.main.main",
    "يدف_بويلد_ابس_مين_هاندل_كومبليتيونس": "idf_build_apps.main.handle_completions",
    "يدف_بويلد_ابس_مين_يدف_بويلد_ابس_كلي_فورماتير": "idf_build_apps.main.IdfBuildAppsCliFormatter",
    "يدف_بويلد_ابس_وتيلس_أساس_موديل": "idf_build_apps.utils.BaseModel",
    "يدف_بويلد_ابس_وتيلس_أسقط_لاشيء_كوارجس": "idf_build_apps.utils.drop_none_kwargs",
    "يدف_بويلد_ابس_وتيلس_إعداد_رول": "idf_build_apps.utils.ConfigRule",
    "يدف_بويلد_ابس_وتيلس_إعداد_روليس_فروم_نص": "idf_build_apps.utils.config_rules_from_str",
    "يدف_بويلد_ابس_وتيلس_إلى_ابسولوت_مسار": "idf_build_apps.utils.to_absolute_path",
    "يدف_بويلد_ابس_وتيلس_إلى_ضبط": "idf_build_apps.utils.to_set",
    "يدف_بويلد_ابس_وتيلس_إلى_فيرسيون": "idf_build_apps.utils.to_version",
    "يدف_بويلد_ابس_وتيلس_إلى_قائمة": "idf_build_apps.utils.to_list",
    "يدف_بويلد_ابس_وتيلس_اوتوكومبليت_اكتيفاتيون_خطأ": "idf_build_apps.utils.AutocompleteActivationError",
    "يدف_بويلد_ابس_وتيلس_بويلد_خطأ": "idf_build_apps.utils.BuildError",
    "يدف_بويلد_ابس_وتيلس_جد_أول_طابق": "idf_build_apps.utils.find_first_match",
    "يدف_بويلد_ابس_وتيلس_جلب_باراليل_بدء_إيقاف": "idf_build_apps.utils.get_parallel_start_stop",
    "يدف_بويلد_ابس_وتيلس_رمدير": "idf_build_apps.utils.rmdir",
    "يدف_بويلد_ابس_وتيلس_سوبروسيس_شغّل": "idf_build_apps.utils.subprocess_run",
    "يدف_بويلد_ابس_وتيلس_سيميكولون_سيباراتيد_نص_إلى_قائمة": "idf_build_apps.utils.semicolon_separated_str_to_list",
    "يدف_بويلد_ابس_وتيلس_فيليس_مطابقات_باتيرنس": "idf_build_apps.utils.files_matches_patterns",
    "يدف_بويلد_ابس_وتيلس_ينفاليد_كوماند": "idf_build_apps.utils.InvalidCommand",
    "يدف_بويلد_ابس_وتيلس_ينفاليد_مانيفيست": "idf_build_apps.utils.InvalidManifest",
    "يدف_بويلد_ابس_وتيلس_ينفاليد_يف_كلاوس": "idf_build_apps.utils.InvalidIfClause",
    "يدف_بويلد_ابس_وتيلس_ينفاليد_ينبوت": "idf_build_apps.utils.InvalidInput",
    "يدف_بويلد_ابس_يامل_بارسير_بارس": "idf_build_apps.yaml.parser.parse",
    "يدف_بويلد_ابس_يامل_بارسير_بارس_بوستفيكسيس": "idf_build_apps.yaml.parser.parse_postfixes",
    "يدف_بويلد_ابس_يامل_بارسير_سطّح_كومون_كومبونينتس": "idf_build_apps.yaml.parser.flatten_common_components",
}

IDF_BUILD_APPS_CONSTS = {
    "يدف_بويلد_ابس_اب_IDF_PY": "idf_build_apps.app.IDF_PY",
    "يدف_بويلد_ابس_اب_IDF_SIZE_PY": "idf_build_apps.app.IDF_SIZE_PY",
    "يدف_بويلد_ابس_اب_IDF_فيرسيون_MAJOR": "idf_build_apps.app.IDF_VERSION_MAJOR",
    "يدف_بويلد_ابس_اب_IDF_فيرسيون_MINOR": "idf_build_apps.app.IDF_VERSION_MINOR",
    "يدف_بويلد_ابس_اب_IDF_فيرسيون_PATCH": "idf_build_apps.app.IDF_VERSION_PATCH",
    "يدف_بويلد_ابس_اب_اب_FULL_NAME_بلاسيهولدير": "idf_build_apps.app.App.FULL_NAME_PLACEHOLDER",
    "يدف_بويلد_ابس_اب_اب_IDF_فيرسيون_بلاسيهولدير": "idf_build_apps.app.App.IDF_VERSION_PLACEHOLDER",
    "يدف_بويلد_ابس_اب_اب_INDEX_بلاسيهولدير": "idf_build_apps.app.App.INDEX_PLACEHOLDER",
    "يدف_بويلد_ابس_اب_اب_LOG_DEBUG_LINES": "idf_build_apps.app.App.LOG_DEBUG_LINES",
    "يدف_بويلد_ابس_اب_اب_NAME_بلاسيهولدير": "idf_build_apps.app.App.NAME_PLACEHOLDER",
    "يدف_بويلد_ابس_اب_اب_تارجيت_بلاسيهولدير": "idf_build_apps.app.App.TARGET_PLACEHOLDER",
    "يدف_بويلد_ابس_اب_اب_ويلدكارد_بلاسيهولدير": "idf_build_apps.app.App.WILDCARD_PLACEHOLDER",
    "يدف_بويلد_ابس_اب_افتراضي_سدكونفيج": "idf_build_apps.app.DEFAULT_SDKCONFIG",
    "يدف_بويلد_ابس_اب_بروجيكت_ديسكريبتيون_JSON": "idf_build_apps.app.PROJECT_DESCRIPTION_JSON",
    "يدف_بويلد_ابس_اب_ماك_اب_MAKE_بروجيكت_LINE": "idf_build_apps.app.MakeApp.MAKE_PROJECT_LINE",
    "يدف_بويلد_ابس_ارجس_IDF_BUILD_APPS_TOML_FN": "idf_build_apps.args.IDF_BUILD_APPS_TOML_FN",
    "يدف_بويلد_ابس_ارجس_أساس_ارجومينتس_بيبروجيكت_TOML_DEPTH": "idf_build_apps.args.BaseArguments.PYPROJECT_TOML_DEPTH",
    "يدف_بويلد_ابس_ارجس_بويلد_ارجومينتس_باراليل_INDEX_بلاسيهولدير": "idf_build_apps.args.BuildArguments.PARALLEL_INDEX_PLACEHOLDER",
    "يدف_بويلد_ابس_فيندورس_بيدانتيك_ساورسيس_IDF_BUILD_APPS_TOML_FN": "idf_build_apps.vendors.pydantic_sources.IDF_BUILD_APPS_TOML_FN",
    "يدف_بويلد_ابس_كونستانتس_IDF_BUILD_APPS_TOML_FN": "idf_build_apps.constants.IDF_BUILD_APPS_TOML_FN",
    "يدف_بويلد_ابس_كونستانتس_IDF_PATH": "idf_build_apps.constants.IDF_PATH",
    "يدف_بويلد_ابس_كونستانتس_IDF_PY": "idf_build_apps.constants.IDF_PY",
    "يدف_بويلد_ابس_كونستانتس_IDF_SIZE_PY": "idf_build_apps.constants.IDF_SIZE_PY",
    "يدف_بويلد_ابس_كونستانتس_IDF_فيرسيون_MAJOR": "idf_build_apps.constants.IDF_VERSION_MAJOR",
    "يدف_بويلد_ابس_كونستانتس_IDF_فيرسيون_MINOR": "idf_build_apps.constants.IDF_VERSION_MINOR",
    "يدف_بويلد_ابس_كونستانتس_IDF_فيرسيون_PATCH": "idf_build_apps.constants.IDF_VERSION_PATCH",
    "يدف_بويلد_ابس_كونستانتس_افتراضي_سدكونفيج": "idf_build_apps.constants.DEFAULT_SDKCONFIG",
    "يدف_بويلد_ابس_كونستانتس_بروجيكت_ديسكريبتيون_JSON": "idf_build_apps.constants.PROJECT_DESCRIPTION_JSON",
    "يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_ديسابليد": "idf_build_apps.constants.BuildStatus.DISABLED",
    "يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_سكيبيد": "idf_build_apps.constants.BuildStatus.SKIPPED",
    "يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_سوكسيس": "idf_build_apps.constants.BuildStatus.SUCCESS",
    "يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_شاولد_BE_BUILT": "idf_build_apps.constants.BuildStatus.SHOULD_BE_BUILT",
    "يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_فيليد": "idf_build_apps.constants.BuildStatus.FAILED",
    "يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_ونكنون": "idf_build_apps.constants.BuildStatus.UNKNOWN",
    "يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_CHECK_مانيفيست_RULES": "idf_build_apps.manifest.manifest.Manifest.CHECK_MANIFEST_RULES",
    "يدف_بويلد_ابس_مين_يدف_بويلد_ابس_كلي_فورماتير_LINE_SEP": "idf_build_apps.main.IdfBuildAppsCliFormatter.LINE_SEP",
}

IMPORT_MODULES = ['idf_build_apps', 'idf_build_apps.app', 'idf_build_apps.args', 'idf_build_apps.autocompletions', 'idf_build_apps.constants', 'idf_build_apps.finder', 'idf_build_apps.junit.report', 'idf_build_apps.junit.utils', 'idf_build_apps.log', 'idf_build_apps.main', 'idf_build_apps.manifest', 'idf_build_apps.manifest.manifest', 'idf_build_apps.session_args', 'idf_build_apps.utils', 'idf_build_apps.vendors.pydantic_sources', 'idf_build_apps.yaml.parser']
IMPORT_CHECK = r"(?<![\w.])(?:idf_build_apps)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IDF_BUILD_APPS_HELP = [
    "# idf_build_apps - مكتبة idf_build_apps للغة APL",
]

_IDF_BUILD_APPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _idf_build_apps_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IDF_BUILD_APPS_CONSTS:
        return IDF_BUILD_APPS_CONSTS[word]
    if word in IDF_BUILD_APPS_FUNCS:
        return IDF_BUILD_APPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IDF_BUILD_APPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IDF_BUILD_APPS_TOKEN.sub(_idf_build_apps_replace, text)
