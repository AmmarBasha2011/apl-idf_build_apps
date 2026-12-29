Last updated: 2026-12-08

# مكتبة idf_build_apps للغة APL

مكتبة idf_build_apps للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `idf_build_apps`.

## التثبيت

```
عمار مكتبة تحميل idf_build_apps
```

أو من داخل مشروعك:

```apl
استورد idf_build_apps
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `idf_build_apps`، فلازم تكون متسطبة:

```
pip install idf-build-apps
```

## الكلمات اللي بتضيفها

**151 عنصراً عربياً** (الدوال: 115، الثوابت: 36).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يدف_بويلد_ابس_اب_C_ماك_اب` | `idf_build_apps.app.CMakeApp` | دالة |
| `يدف_بويلد_ابس_اب_C_ماك_اب_موديل_بوست_ينيت` | `idf_build_apps.app.CMakeApp.model_post_init` | دالة |
| `يدف_بويلد_ابس_اب_C_ماك_اب_هل_اب` | `idf_build_apps.app.CMakeApp.is_app` | دالة |
| `يدف_بويلد_ابس_اب_اب` | `idf_build_apps.app.App` | دالة |
| `يدف_بويلد_ابس_اب_اب_إلى_جسون` | `idf_build_apps.app.App.to_json` | دالة |
| `يدف_بويلد_ابس_اب_اب_اكتب_حجم_جسون` | `idf_build_apps.app.App.write_size_json` | دالة |
| `يدف_بويلد_ابس_اب_اب_بويلد` | `idf_build_apps.app.App.build` | دالة |
| `يدف_بويلد_ابس_اب_اب_تشيك_شاولد_بويلد` | `idf_build_apps.app.App.check_should_build` | دالة |
| `يدف_بويلد_ابس_اب_اب_تشيك_شاولد_تيست` | `idf_build_apps.app.App.check_should_test` | دالة |
| `يدف_بويلد_ابس_اب_اب_ديسيرياليزير` | `idf_build_apps.app.AppDeserializer` | دالة |
| `يدف_بويلد_ابس_اب_اب_ديسيرياليزير_فروم_جسون` | `idf_build_apps.app.AppDeserializer.from_json` | دالة |
| `يدف_بويلد_ابس_اب_اب_ديسيرياليزير_فروم_جسون_قائمة` | `idf_build_apps.app.AppDeserializer.from_json_list` | دالة |
| `يدف_بويلد_ابس_اب_اب_ريكورد_بويلد_دوراتيون` | `idf_build_apps.app.App.record_build_duration` | دالة |
| `يدف_بويلد_ابس_اب_اب_فروم_انوثير` | `idf_build_apps.app.App.from_another` | دالة |
| `يدف_بويلد_ابس_اب_اب_موديل_بوست_ينيت` | `idf_build_apps.app.App.model_post_init` | دالة |
| `يدف_بويلد_ابس_اب_اب_هل_اب` | `idf_build_apps.app.App.is_app` | دالة |
| `يدف_بويلد_ابس_اب_اب_هل_خطأ_ور_وارنينج` | `idf_build_apps.app.App.is_error_or_warning` | دالة |
| `يدف_بويلد_ابس_اب_اب_هل_موديفيد` | `idf_build_apps.app.App.is_modified` | دالة |
| `يدف_بويلد_ابس_اب_ماك_اب` | `idf_build_apps.app.MakeApp` | دالة |
| `يدف_بويلد_ابس_اب_ماك_اب_موديل_بوست_ينيت` | `idf_build_apps.app.MakeApp.model_post_init` | دالة |
| `يدف_بويلد_ابس_اب_ماك_اب_هل_اب` | `idf_build_apps.app.MakeApp.is_app` | دالة |
| `يدف_بويلد_ابس_ارجس_أساس_ارجومينتس` | `idf_build_apps.args.BaseArguments` | دالة |
| `يدف_بويلد_ابس_ارجس_أساس_ارجومينتس_سيتينجس_كوستوميس_ساورسيس` | `idf_build_apps.args.BaseArguments.settings_customise_sources` | دالة |
| `يدف_بويلد_ابس_ارجس_أساس_ارجومينتس_يكسباند_فيلد_فارس` | `idf_build_apps.args.BaseArguments.expand_field_vars` | دالة |
| `يدف_بويلد_ابس_ارجس_أضف_ارجس_إلى_بارسير` | `idf_build_apps.args.add_args_to_parser` | دالة |
| `يدف_بويلد_ابس_ارجس_أضف_ارجس_إلى_وبج_دوك_اس_بارامس` | `idf_build_apps.args.add_args_to_obj_doc_as_params` | دالة |
| `يدف_بويلد_ابس_ارجس_ابلي_إعداد_ملف` | `idf_build_apps.args.apply_config_file` | دالة |
| `يدف_بويلد_ابس_ارجس_بويلد_ارجومينتس` | `idf_build_apps.args.BuildArguments` | دالة |
| `يدف_بويلد_ابس_ارجس_بويلد_ارجومينتس_موديل_بوست_ينيت` | `idf_build_apps.args.BuildArguments.model_post_init` | دالة |
| `يدف_بويلد_ابس_ارجس_جد_ارجومينتس` | `idf_build_apps.args.FindArguments` | دالة |
| `يدف_بويلد_ابس_ارجس_جد_ارجومينتس_موديل_بوست_ينيت` | `idf_build_apps.args.FindArguments.model_post_init` | دالة |
| `يدف_بويلد_ابس_ارجس_جد_بويلد_ارجومينتس` | `idf_build_apps.args.FindBuildArguments` | دالة |
| `يدف_بويلد_ابس_ارجس_جد_بويلد_ارجومينتس_موديل_بوست_ينيت` | `idf_build_apps.args.FindBuildArguments.model_post_init` | دالة |
| `يدف_بويلد_ابس_ارجس_جلب_كلي_خيار` | `idf_build_apps.args.get_cli_option` | دالة |
| `يدف_بويلد_ابس_ارجس_جلوبال_ارجومينتس` | `idf_build_apps.args.GlobalArguments` | دالة |
| `يدف_بويلد_ابس_ارجس_جلوبال_ارجومينتس_موديل_بوست_ينيت` | `idf_build_apps.args.GlobalArguments.model_post_init` | دالة |
| `يدف_بويلد_ابس_ارجس_ديبيندينسي_دريفين_بويلد_ارجومينتس` | `idf_build_apps.args.DependencyDrivenBuildArguments` | دالة |
| `يدف_بويلد_ابس_ارجس_ديبيندينسي_دريفين_بويلد_ارجومينتس_موديل_بوست_ينيت` | `idf_build_apps.args.DependencyDrivenBuildArguments.model_post_init` | دالة |
| `يدف_بويلد_ابس_ارجس_فرّغ_مانيفيست_شا_ارجومينتس` | `idf_build_apps.args.DumpManifestShaArguments` | دالة |
| `يدف_بويلد_ابس_ارجس_فرّغ_مانيفيست_شا_ارجومينتس_موديل_بوست_ينيت` | `idf_build_apps.args.DumpManifestShaArguments.model_post_init` | دالة |
| `يدف_بويلد_ابس_ارجس_كلي_خيار` | `idf_build_apps.args.CliOption` | دالة |
| `يدف_بويلد_ابس_ارجس_يكسباند_فارس` | `idf_build_apps.args.expand_vars` | دالة |
| `يدف_بويلد_ابس_اوتوكومبليتيونس_ألحق_إلى_ملف` | `idf_build_apps.autocompletions.append_to_file` | دالة |
| `يدف_بويلد_ابس_اوتوكومبليتيونس_فعّل_كومبليتيونس` | `idf_build_apps.autocompletions.activate_completions` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_ريبورت` | `idf_build_apps.junit.report.TestReport` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_ريبورت_إنشاء_تيست_ريبورت` | `idf_build_apps.junit.report.TestReport.create_test_report` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_سويت` | `idf_build_apps.junit.report.TestSuite` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_سويت_أضف_تيست_كاس` | `idf_build_apps.junit.report.TestSuite.add_test_case` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_سويت_إلى_كسمل_يليم` | `idf_build_apps.junit.report.TestSuite.to_xml_elem` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_كاس` | `idf_build_apps.junit.report.TestCase` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_كاس_إلى_كسمل_يليم` | `idf_build_apps.junit.report.TestCase.to_xml_elem` | دالة |
| `يدف_بويلد_ابس_جونيت_ريبورت_تيست_كاس_فروم_اب` | `idf_build_apps.junit.report.TestCase.from_app` | دالة |
| `يدف_بويلد_ابس_جونيت_وتيلس_جلب_بروسيسور_اسم` | `idf_build_apps.junit.utils.get_processor_name` | دالة |
| `يدف_بويلد_ابس_جونيت_وتيلس_جلب_حجم` | `idf_build_apps.junit.utils.get_size` | دالة |
| `يدف_بويلد_ابس_جونيت_وتيلس_جلب_سيس_معلومات` | `idf_build_apps.junit.utils.get_sys_info` | دالة |
| `يدف_بويلد_ابس_سجل_جلب_ريتش_سجل_هاندلير` | `idf_build_apps.log.get_rich_log_handler` | دالة |
| `يدف_بويلد_ابس_سجل_سيتوب_تسجيل` | `idf_build_apps.log.setup_logging` | دالة |
| `يدف_بويلد_ابس_سيسيون_ارجس_سيسيون_ارجس` | `idf_build_apps.session_args.SessionArgs` | دالة |
| `يدف_بويلد_ابس_سيسيون_ارجس_سيسيون_ارجس_ضبط` | `idf_build_apps.session_args.SessionArgs.set` | دالة |
| `يدف_بويلد_ابس_سيسيون_ارجس_سيسيون_ارجس_كلين` | `idf_build_apps.session_args.SessionArgs.clean` | دالة |
| `يدف_بويلد_ابس_فيندورس_بيدانتيك_ساورسيس_بيبروجيكت_تومل_إعداد_سيتينجس_ساورك` | `idf_build_apps.vendors.pydantic_sources.PyprojectTomlConfigSettingsSource` | دالة |
| `يدف_بويلد_ابس_فيندورس_بيدانتيك_ساورسيس_تومل_إعداد_سيتينجس_ساورك` | `idf_build_apps.vendors.pydantic_sources.TomlConfigSettingsSource` | دالة |
| `يدف_بويلد_ابس_فيندير_جد_اب_كونفيجس` | `idf_build_apps.finder.find_app_configs` | دالة |
| `يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس` | `idf_build_apps.constants.BuildStatus` | دالة |
| `يدف_بويلد_ابس_مانيفيست_فولدير_رول_اتر` | `idf_build_apps.manifest.folder_rule_attr` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_افتراضي_رول` | `idf_build_apps.manifest.manifest.DefaultRule` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_ريسيت_افتراضي_بويلد_تارجيتس` | `idf_build_apps.manifest.manifest.reset_default_build_targets` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_سويتش_كلاوس` | `idf_build_apps.manifest.manifest.SwitchClause` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_سويتش_كلاوس_جلب_قيمة` | `idf_build_apps.manifest.manifest.SwitchClause.get_value` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_فولدير_رول` | `idf_build_apps.manifest.manifest.FolderRule` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_فولدير_رول_ينابل_بويلد_تارجيتس` | `idf_build_apps.manifest.manifest.FolderRule.enable_build_targets` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_فولدير_رول_ينابل_تيست_تارجيتس` | `idf_build_apps.manifest.manifest.FolderRule.enable_test_targets` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست` | `idf_build_apps.manifest.manifest.Manifest` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ديبيندس_فيليباتيرنس` | `idf_build_apps.manifest.manifest.Manifest.depends_filepatterns` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ديبيندس_كومبونينتس` | `idf_build_apps.manifest.manifest.Manifest.depends_components` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ديف_شا_ويث_فيليباث` | `idf_build_apps.manifest.manifest.Manifest.diff_sha_with_filepath` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_فروم_فيليس` | `idf_build_apps.manifest.manifest.Manifest.from_files` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_فروم_ملف` | `idf_build_apps.manifest.manifest.Manifest.from_file` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_فرّغ_شا_قيم` | `idf_build_apps.manifest.manifest.Manifest.dump_sha_values` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_موست_سويتابل_رول` | `idf_build_apps.manifest.manifest.Manifest.most_suitable_rule` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ينابل_بويلد_تارجيتس` | `idf_build_apps.manifest.manifest.Manifest.enable_build_targets` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_ينابل_تيست_تارجيتس` | `idf_build_apps.manifest.manifest.Manifest.enable_test_targets` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_يف_كلاوس` | `idf_build_apps.manifest.manifest.IfClause` | دالة |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_يف_كلاوس_جلب_قيمة` | `idf_build_apps.manifest.manifest.IfClause.get_value` | دالة |
| `يدف_بويلد_ابس_مين_بويلد_ابس` | `idf_build_apps.main.build_apps` | دالة |
| `يدف_بويلد_ابس_مين_جد_ابس` | `idf_build_apps.main.find_apps` | دالة |
| `يدف_بويلد_ابس_مين_جسون_إلى_اب` | `idf_build_apps.main.json_to_app` | دالة |
| `يدف_بويلد_ابس_مين_جسون_قائمة_فيليس_إلى_ابس` | `idf_build_apps.main.json_list_files_to_apps` | دالة |
| `يدف_بويلد_ابس_مين_جلب_بارسير` | `idf_build_apps.main.get_parser` | دالة |
| `يدف_بويلد_ابس_مين_مين` | `idf_build_apps.main.main` | دالة |
| `يدف_بويلد_ابس_مين_هاندل_كومبليتيونس` | `idf_build_apps.main.handle_completions` | دالة |
| `يدف_بويلد_ابس_مين_يدف_بويلد_ابس_كلي_فورماتير` | `idf_build_apps.main.IdfBuildAppsCliFormatter` | دالة |
| `يدف_بويلد_ابس_وتيلس_أساس_موديل` | `idf_build_apps.utils.BaseModel` | دالة |
| `يدف_بويلد_ابس_وتيلس_أسقط_لاشيء_كوارجس` | `idf_build_apps.utils.drop_none_kwargs` | دالة |
| `يدف_بويلد_ابس_وتيلس_إعداد_رول` | `idf_build_apps.utils.ConfigRule` | دالة |
| `يدف_بويلد_ابس_وتيلس_إعداد_روليس_فروم_نص` | `idf_build_apps.utils.config_rules_from_str` | دالة |
| `يدف_بويلد_ابس_وتيلس_إلى_ابسولوت_مسار` | `idf_build_apps.utils.to_absolute_path` | دالة |
| `يدف_بويلد_ابس_وتيلس_إلى_ضبط` | `idf_build_apps.utils.to_set` | دالة |
| `يدف_بويلد_ابس_وتيلس_إلى_فيرسيون` | `idf_build_apps.utils.to_version` | دالة |
| `يدف_بويلد_ابس_وتيلس_إلى_قائمة` | `idf_build_apps.utils.to_list` | دالة |
| `يدف_بويلد_ابس_وتيلس_اوتوكومبليت_اكتيفاتيون_خطأ` | `idf_build_apps.utils.AutocompleteActivationError` | دالة |
| `يدف_بويلد_ابس_وتيلس_بويلد_خطأ` | `idf_build_apps.utils.BuildError` | دالة |
| `يدف_بويلد_ابس_وتيلس_جد_أول_طابق` | `idf_build_apps.utils.find_first_match` | دالة |
| `يدف_بويلد_ابس_وتيلس_جلب_باراليل_بدء_إيقاف` | `idf_build_apps.utils.get_parallel_start_stop` | دالة |
| `يدف_بويلد_ابس_وتيلس_رمدير` | `idf_build_apps.utils.rmdir` | دالة |
| `يدف_بويلد_ابس_وتيلس_سوبروسيس_شغّل` | `idf_build_apps.utils.subprocess_run` | دالة |
| `يدف_بويلد_ابس_وتيلس_سيميكولون_سيباراتيد_نص_إلى_قائمة` | `idf_build_apps.utils.semicolon_separated_str_to_list` | دالة |
| `يدف_بويلد_ابس_وتيلس_فيليس_مطابقات_باتيرنس` | `idf_build_apps.utils.files_matches_patterns` | دالة |
| `يدف_بويلد_ابس_وتيلس_ينفاليد_كوماند` | `idf_build_apps.utils.InvalidCommand` | دالة |
| `يدف_بويلد_ابس_وتيلس_ينفاليد_مانيفيست` | `idf_build_apps.utils.InvalidManifest` | دالة |
| `يدف_بويلد_ابس_وتيلس_ينفاليد_يف_كلاوس` | `idf_build_apps.utils.InvalidIfClause` | دالة |
| `يدف_بويلد_ابس_وتيلس_ينفاليد_ينبوت` | `idf_build_apps.utils.InvalidInput` | دالة |
| `يدف_بويلد_ابس_يامل_بارسير_بارس` | `idf_build_apps.yaml.parser.parse` | دالة |
| `يدف_بويلد_ابس_يامل_بارسير_بارس_بوستفيكسيس` | `idf_build_apps.yaml.parser.parse_postfixes` | دالة |
| `يدف_بويلد_ابس_يامل_بارسير_سطّح_كومون_كومبونينتس` | `idf_build_apps.yaml.parser.flatten_common_components` | دالة |
| `يدف_بويلد_ابس_اب_IDF_PY` | `idf_build_apps.app.IDF_PY` | ثابت |
| `يدف_بويلد_ابس_اب_IDF_SIZE_PY` | `idf_build_apps.app.IDF_SIZE_PY` | ثابت |
| `يدف_بويلد_ابس_اب_IDF_فيرسيون_MAJOR` | `idf_build_apps.app.IDF_VERSION_MAJOR` | ثابت |
| `يدف_بويلد_ابس_اب_IDF_فيرسيون_MINOR` | `idf_build_apps.app.IDF_VERSION_MINOR` | ثابت |
| `يدف_بويلد_ابس_اب_IDF_فيرسيون_PATCH` | `idf_build_apps.app.IDF_VERSION_PATCH` | ثابت |
| `يدف_بويلد_ابس_اب_اب_FULL_NAME_بلاسيهولدير` | `idf_build_apps.app.App.FULL_NAME_PLACEHOLDER` | ثابت |
| `يدف_بويلد_ابس_اب_اب_IDF_فيرسيون_بلاسيهولدير` | `idf_build_apps.app.App.IDF_VERSION_PLACEHOLDER` | ثابت |
| `يدف_بويلد_ابس_اب_اب_INDEX_بلاسيهولدير` | `idf_build_apps.app.App.INDEX_PLACEHOLDER` | ثابت |
| `يدف_بويلد_ابس_اب_اب_LOG_DEBUG_LINES` | `idf_build_apps.app.App.LOG_DEBUG_LINES` | ثابت |
| `يدف_بويلد_ابس_اب_اب_NAME_بلاسيهولدير` | `idf_build_apps.app.App.NAME_PLACEHOLDER` | ثابت |
| `يدف_بويلد_ابس_اب_اب_تارجيت_بلاسيهولدير` | `idf_build_apps.app.App.TARGET_PLACEHOLDER` | ثابت |
| `يدف_بويلد_ابس_اب_اب_ويلدكارد_بلاسيهولدير` | `idf_build_apps.app.App.WILDCARD_PLACEHOLDER` | ثابت |
| `يدف_بويلد_ابس_اب_افتراضي_سدكونفيج` | `idf_build_apps.app.DEFAULT_SDKCONFIG` | ثابت |
| `يدف_بويلد_ابس_اب_بروجيكت_ديسكريبتيون_JSON` | `idf_build_apps.app.PROJECT_DESCRIPTION_JSON` | ثابت |
| `يدف_بويلد_ابس_اب_ماك_اب_MAKE_بروجيكت_LINE` | `idf_build_apps.app.MakeApp.MAKE_PROJECT_LINE` | ثابت |
| `يدف_بويلد_ابس_ارجس_IDF_BUILD_APPS_TOML_FN` | `idf_build_apps.args.IDF_BUILD_APPS_TOML_FN` | ثابت |
| `يدف_بويلد_ابس_ارجس_أساس_ارجومينتس_بيبروجيكت_TOML_DEPTH` | `idf_build_apps.args.BaseArguments.PYPROJECT_TOML_DEPTH` | ثابت |
| `يدف_بويلد_ابس_ارجس_بويلد_ارجومينتس_باراليل_INDEX_بلاسيهولدير` | `idf_build_apps.args.BuildArguments.PARALLEL_INDEX_PLACEHOLDER` | ثابت |
| `يدف_بويلد_ابس_فيندورس_بيدانتيك_ساورسيس_IDF_BUILD_APPS_TOML_FN` | `idf_build_apps.vendors.pydantic_sources.IDF_BUILD_APPS_TOML_FN` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_IDF_BUILD_APPS_TOML_FN` | `idf_build_apps.constants.IDF_BUILD_APPS_TOML_FN` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_IDF_PATH` | `idf_build_apps.constants.IDF_PATH` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_IDF_PY` | `idf_build_apps.constants.IDF_PY` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_IDF_SIZE_PY` | `idf_build_apps.constants.IDF_SIZE_PY` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_IDF_فيرسيون_MAJOR` | `idf_build_apps.constants.IDF_VERSION_MAJOR` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_IDF_فيرسيون_MINOR` | `idf_build_apps.constants.IDF_VERSION_MINOR` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_IDF_فيرسيون_PATCH` | `idf_build_apps.constants.IDF_VERSION_PATCH` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_افتراضي_سدكونفيج` | `idf_build_apps.constants.DEFAULT_SDKCONFIG` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_بروجيكت_ديسكريبتيون_JSON` | `idf_build_apps.constants.PROJECT_DESCRIPTION_JSON` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_ديسابليد` | `idf_build_apps.constants.BuildStatus.DISABLED` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_سكيبيد` | `idf_build_apps.constants.BuildStatus.SKIPPED` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_سوكسيس` | `idf_build_apps.constants.BuildStatus.SUCCESS` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_شاولد_BE_BUILT` | `idf_build_apps.constants.BuildStatus.SHOULD_BE_BUILT` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_فيليد` | `idf_build_apps.constants.BuildStatus.FAILED` | ثابت |
| `يدف_بويلد_ابس_كونستانتس_بويلد_ستاتوس_ونكنون` | `idf_build_apps.constants.BuildStatus.UNKNOWN` | ثابت |
| `يدف_بويلد_ابس_مانيفيست_مانيفيست_مانيفيست_CHECK_مانيفيست_RULES` | `idf_build_apps.manifest.manifest.Manifest.CHECK_MANIFEST_RULES` | ثابت |
| `يدف_بويلد_ابس_مين_يدف_بويلد_ابس_كلي_فورماتير_LINE_SEP` | `idf_build_apps.main.IdfBuildAppsCliFormatter.LINE_SEP` | ثابت |
