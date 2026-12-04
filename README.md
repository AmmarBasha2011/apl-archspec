# مكتبة archspec للغة APL

مكتبة archspec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `archspec`.

## التثبيت

```
عمار مكتبة تحميل archspec
```

أو من داخل مشروعك:

```apl
استورد archspec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `archspec`، فلازم تكون متسطبة:

```
pip install archspec
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 35، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ارتشسبيك_كبو_الياس_أي_من` | `archspec.cpu.alias.any_of` | دالة |
| `ارتشسبيك_كبو_الياس_الياس_محمول` | `archspec.cpu.alias.alias_predicate` | دالة |
| `ارتشسبيك_كبو_الياس_ريسون` | `archspec.cpu.alias.reason` | دالة |
| `ارتشسبيك_كبو_الياس_فاميليس` | `archspec.cpu.alias.families` | دالة |
| `ارتشسبيك_كبو_الياس_فيتور_الياس_تيست` | `archspec.cpu.alias.FeatureAliasTest` | دالة |
| `ارتشسبيك_كبو_ديتيكت_بارتيال_وارتش` | `archspec.cpu.detect.partial_uarch` | دالة |
| `ارتشسبيك_كبو_ديتيكت_براند_نص` | `archspec.cpu.detect.brand_string` | دالة |
| `ارتشسبيك_كبو_ديتيكت_بروك_كبوينفو` | `archspec.cpu.detect.proc_cpuinfo` | دالة |
| `ارتشسبيك_كبو_ديتيكت_ديتيكتيد_معلومات` | `archspec.cpu.detect.detected_info` | دالة |
| `ارتشسبيك_كبو_ديتيكت_ديتيكتيون` | `archspec.cpu.detect.detection` | دالة |
| `ارتشسبيك_كبو_ديتيكت_سيسكتل_معلومات` | `archspec.cpu.detect.sysctl_info` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كبويد_معلومات` | `archspec.cpu.detect.cpuid_info` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كبويد_معلومات_كوليكتور` | `archspec.cpu.detect.CpuidInfoCollector` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كبويد_معلومات_كوليكتور_براند_نص` | `archspec.cpu.detect.CpuidInfoCollector.brand_string` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كومباتيبل_ميكرورتشيتيكتوريس` | `archspec.cpu.detect.compatible_microarchitectures` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك` | `archspec.cpu.detect.compatibility_check` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_ارتش_64` | `archspec.cpu.detect.compatibility_check_for_aarch64` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_بوير` | `archspec.cpu.detect.compatibility_check_for_power` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_ريسكف_64` | `archspec.cpu.detect.compatibility_check_for_riscv64` | دالة |
| `ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_كس_86_64` | `archspec.cpu.detect.compatibility_check_for_x86_64` | دالة |
| `ارتشسبيك_كبو_ديتيكت_وهي_نوت` | `archspec.cpu.detect.why_not` | دالة |
| `ارتشسبيك_كبو_ستشيما_كسول_ديكتيوناري` | `archspec.cpu.schema.LazyDictionary` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ارتشسبيك_خطأ` | `archspec.cpu.microarchitecture.ArchspecError` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_جينيريك_ميكرورتشيتيكتور` | `archspec.cpu.microarchitecture.generic_microarchitecture` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_فيرسيون_كومبونينتس` | `archspec.cpu.microarchitecture.version_components` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_كويرك_تارجيت_ناميس` | `archspec.cpu.microarchitecture.coerce_target_names` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور` | `archspec.cpu.microarchitecture.Microarchitecture` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_إلى_قاموس` | `archspec.cpu.microarchitecture.Microarchitecture.to_dict` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_تري` | `archspec.cpu.microarchitecture.Microarchitecture.tree` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_فروم_قاموس` | `archspec.cpu.microarchitecture.Microarchitecture.from_dict` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_وبتيميزاتيون_أعلام` | `archspec.cpu.microarchitecture.Microarchitecture.optimization_flags` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ونسوبورتيد_ميكرورتشيتيكتور` | `archspec.cpu.microarchitecture.UnsupportedMicroarchitecture` | دالة |
| `ارتشسبيك_كبو_ميكرورتشيتيكتور_ينفاليد_كومبيلير_فيرسيون` | `archspec.cpu.microarchitecture.InvalidCompilerVersion` | دالة |
| `ارتشسبيك_كلي_كبو` | `archspec.cli.cpu` | دالة |
| `ارتشسبيك_كلي_مين` | `archspec.cli.main` | دالة |
| `ارتشسبيك_كبو_ديتيكت_PPC64` | `archspec.cpu.detect.PPC64` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_X86_64` | `archspec.cpu.detect.X86_64` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_ارتش64` | `archspec.cpu.detect.AARCH64` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_بك64ل` | `archspec.cpu.detect.PPC64LE` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_ريسكف64` | `archspec.cpu.detect.RISCV64` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_BRAND_نص` | `archspec.cpu.detect.MACHDEP_CPU_BRAND_STRING` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_LEAF7_فيتوريس` | `archspec.cpu.detect.MACHDEP_CPU_LEAF7_FEATURES` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_فيتوريس` | `archspec.cpu.detect.MACHDEP_CPU_FEATURES` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_فيندور` | `archspec.cpu.detect.MACHDEP_CPU_VENDOR` | ثابت |
| `ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_يكستفيتوريس` | `archspec.cpu.detect.MACHDEP_CPU_EXTFEATURES` | ثابت |
| `ارتشسبيك_كبو_ستشيما_DIR_FROM_ينفيرونمينت` | `archspec.cpu.schema.DIR_FROM_ENVIRONMENT` | ثابت |
| `ارتشسبيك_كبو_ستشيما_يكستينسيون_DIR_FROM_ينفيرونمينت` | `archspec.cpu.schema.EXTENSION_DIR_FROM_ENVIRONMENT` | ثابت |
