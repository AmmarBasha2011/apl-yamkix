# مكتبة yamkix للغة APL

مكتبة yamkix للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yamkix`.

## التثبيت

```
عمار مكتبة تحميل yamkix
```

أو من داخل مشروعك:

```apl
استورد yamkix
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yamkix`، فلازم تكون متسطبة:

```
pip install yamkix
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 37، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يامكيكس_إعداد_إنشاء_يامكيكس_إعداد_فروم_تيبير_ارجس` | `yamkix.config.create_yamkix_config_from_typer_args` | دالة |
| `يامكيكس_إعداد_برينت_يامكيكس_إعداد` | `yamkix.config.print_yamkix_config` | دالة |
| `يامكيكس_إعداد_جلب_إعداد_فروم_ارجس` | `yamkix.config.get_config_from_args` | دالة |
| `يامكيكس_إعداد_جلب_افتراضي_يامكيكس_إعداد` | `yamkix.config.get_default_yamkix_config` | دالة |
| `يامكيكس_إعداد_جلب_افتراضي_يامكيكس_ينبوت_اوتبوت_إعداد` | `yamkix.config.get_default_yamkix_input_output_config` | دالة |
| `يامكيكس_إعداد_جلب_سباسيس_قبل_كومينت_فروم_ارجس` | `yamkix.config.get_spaces_before_comment_from_args` | دالة |
| `يامكيكس_إعداد_جلب_يامكيكس_إعداد_فروم_افتراضي` | `yamkix.config.get_yamkix_config_from_default` | دالة |
| `يامكيكس_إعداد_جلب_ينبوت_اوتبوت_إعداد_فروم_ارجس` | `yamkix.config.get_input_output_config_from_args` | دالة |
| `يامكيكس_إعداد_ريس_ينبوت_اوتبوت_وارنينج_يف_نيديد` | `yamkix.config.raise_input_output_warning_if_needed` | دالة |
| `يامكيكس_إعداد_ريس_ينفورك_بلوك_ستيل_وارنينج_يف_نيديد` | `yamkix.config.raise_enforce_block_style_warning_if_needed` | دالة |
| `يامكيكس_إعداد_ريس_ينفورك_داوبل_كوتيس_وارنينج_يف_نيديد` | `yamkix.config.raise_enforce_double_quotes_warning_if_needed` | دالة |
| `يامكيكس_إعداد_يامكيكس_إعداد` | `yamkix.config.YamkixConfig` | دالة |
| `يامكيكس_إعداد_يامكيكس_ينبوت_اوتبوت_إعداد` | `yamkix.config.YamkixInputOutputConfig` | دالة |
| `يامكيكس_ارجس_أضف_يامكيكس_خيارات_إلى_بارسير` | `yamkix.args.add_yamkix_options_to_parser` | دالة |
| `يامكيكس_ارجس_جلب_وفيريد_ور_افتراضي` | `yamkix.args.get_override_or_default` | دالة |
| `يامكيكس_كومينتس_اليجن_كومينتس` | `yamkix.comments.align_comments` | دالة |
| `يامكيكس_كومينتس_بروسيس_سينجل_كومينت` | `yamkix.comments.process_single_comment` | دالة |
| `يامكيكس_كومينتس_بروسيس_كومينتس` | `yamkix.comments.process_comments` | دالة |
| `يامكيكس_كومينتس_بروسيس_كومينتس_فور_تسلسل` | `yamkix.comments.process_comments_for_seq` | دالة |
| `يامكيكس_كومينتس_بروسيس_كومينتس_فور_طبّق` | `yamkix.comments.process_comments_for_map` | دالة |
| `يامكيكس_كومينتس_فيكس_فور_يسوي_29` | `yamkix.comments.fix_for_issue29` | دالة |
| `يامكيكس_كومينتس_يامكيكس_أضف_يول_كومينت` | `yamkix.comments.yamkix_add_eol_comment` | دالة |
| `يامكيكس_هيلبيرس_جلب_كوستوم_ثيم` | `yamkix.helpers.get_custom_theme` | دالة |
| `يامكيكس_هيلبيرس_جلب_يامكيكس_فيرسيون` | `yamkix.helpers.get_yamkix_version` | دالة |
| `يامكيكس_هيلبيرس_ستريب_تريلينج_سباسيس` | `yamkix.helpers.strip_trailing_spaces` | دالة |
| `يامكيكس_هيلبيرس_ستريب_ليدينج_داوبل_سباك` | `yamkix.helpers.strip_leading_double_space` | دالة |
| `يامكيكس_هيلبيرس_ستريب_ليدينج_داوبل_سباك_اند_تريلينج_سباسيس` | `yamkix.helpers.strip_leading_double_space_and_trailing_spaces` | دالة |
| `يامكيكس_هيلبيرس_كونفيرت_سينجل_إلى_داوبل_كوتيس` | `yamkix.helpers.convert_single_to_double_quotes` | دالة |
| `يامكيكس_هيلبيرس_كونفيرت_فلو_إلى_بلوك_ستيل` | `yamkix.helpers.convert_flow_to_block_style` | دالة |
| `يامكيكس_هيلبيرس_نص_هل_كومينت` | `yamkix.helpers.string_is_comment` | دالة |
| `يامكيكس_يامكيكس_راوند_تريب_اند_فورمات` | `yamkix.yamkix.round_trip_and_format` | دالة |
| `يامكيكس_يامكيكس_ملف_بروسيسينج_نتيجة` | `yamkix.yamkix.FileProcessingResult` | دالة |
| `يامكيكس_يامكيكس_يامكيكس_فرّغ_كل` | `yamkix.yamkix.yamkix_dump_all` | دالة |
| `يامكيكس_يامكيكس_يامكيكس_فرّغ_واحد` | `yamkix.yamkix.yamkix_dump_one` | دالة |
| `يامكيكس_يامل_وريتير_جلب_وبينيوناتيد_يامل_وريتير` | `yamkix.yaml_writer.get_opinionated_yaml_writer` | دالة |
| `يامكيكس_يرورس_ينفاليد_تيب_قيمة_خطأ` | `yamkix.errors.InvalidTypValueError` | دالة |
| `يامكيكس_يرورس_ينفاليد_يامل_كونتينت_خطأ` | `yamkix.errors.InvalidYamlContentError` | دالة |
| `يامكيكس_إعداد_STDIN_ديسبلي_NAME` | `yamkix.config.STDIN_DISPLAY_NAME` | ثابت |
| `يامكيكس_إعداد_افتراضي_LINE_WIDTH` | `yamkix.config.DEFAULT_LINE_WIDTH` | ثابت |
| `يامكيكس_إعداد_ستداوت_ديسبلي_NAME` | `yamkix.config.STDOUT_DISPLAY_NAME` | ثابت |
| `يامكيكس_يامل_وريتير_وبينيوناتيد_تسلسل_VALUE` | `yamkix.yaml_writer.OPINIONATED_SEQUENCE_VALUE` | ثابت |
| `يامكيكس_يامل_وريتير_وبينيوناتيد_مابينج_VALUE` | `yamkix.yaml_writer.OPINIONATED_MAPPING_VALUE` | ثابت |
| `يامكيكس_يامل_وريتير_وبينيوناتيد_وفسيت_VALUE` | `yamkix.yaml_writer.OPINIONATED_OFFSET_VALUE` | ثابت |
