"""مولّد تلقائياً — مكتبة archspec لـ APL.

مكتبة archspec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية archspec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCHSPEC_FUNCS = {
    "ارتشسبيك_كبو_الياس_أي_من": "archspec.cpu.alias.any_of",
    "ارتشسبيك_كبو_الياس_الياس_محمول": "archspec.cpu.alias.alias_predicate",
    "ارتشسبيك_كبو_الياس_ريسون": "archspec.cpu.alias.reason",
    "ارتشسبيك_كبو_الياس_فاميليس": "archspec.cpu.alias.families",
    "ارتشسبيك_كبو_الياس_فيتور_الياس_تيست": "archspec.cpu.alias.FeatureAliasTest",
    "ارتشسبيك_كبو_ديتيكت_بارتيال_وارتش": "archspec.cpu.detect.partial_uarch",
    "ارتشسبيك_كبو_ديتيكت_براند_نص": "archspec.cpu.detect.brand_string",
    "ارتشسبيك_كبو_ديتيكت_بروك_كبوينفو": "archspec.cpu.detect.proc_cpuinfo",
    "ارتشسبيك_كبو_ديتيكت_ديتيكتيد_معلومات": "archspec.cpu.detect.detected_info",
    "ارتشسبيك_كبو_ديتيكت_ديتيكتيون": "archspec.cpu.detect.detection",
    "ارتشسبيك_كبو_ديتيكت_سيسكتل_معلومات": "archspec.cpu.detect.sysctl_info",
    "ارتشسبيك_كبو_ديتيكت_كبويد_معلومات": "archspec.cpu.detect.cpuid_info",
    "ارتشسبيك_كبو_ديتيكت_كبويد_معلومات_كوليكتور": "archspec.cpu.detect.CpuidInfoCollector",
    "ارتشسبيك_كبو_ديتيكت_كبويد_معلومات_كوليكتور_براند_نص": "archspec.cpu.detect.CpuidInfoCollector.brand_string",
    "ارتشسبيك_كبو_ديتيكت_كومباتيبل_ميكرورتشيتيكتوريس": "archspec.cpu.detect.compatible_microarchitectures",
    "ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك": "archspec.cpu.detect.compatibility_check",
    "ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_ارتش_64": "archspec.cpu.detect.compatibility_check_for_aarch64",
    "ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_بوير": "archspec.cpu.detect.compatibility_check_for_power",
    "ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_ريسكف_64": "archspec.cpu.detect.compatibility_check_for_riscv64",
    "ارتشسبيك_كبو_ديتيكت_كومباتيبيليتي_تشيك_فور_كس_86_64": "archspec.cpu.detect.compatibility_check_for_x86_64",
    "ارتشسبيك_كبو_ديتيكت_وهي_نوت": "archspec.cpu.detect.why_not",
    "ارتشسبيك_كبو_ستشيما_كسول_ديكتيوناري": "archspec.cpu.schema.LazyDictionary",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ارتشسبيك_خطأ": "archspec.cpu.microarchitecture.ArchspecError",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_جينيريك_ميكرورتشيتيكتور": "archspec.cpu.microarchitecture.generic_microarchitecture",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_فيرسيون_كومبونينتس": "archspec.cpu.microarchitecture.version_components",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_كويرك_تارجيت_ناميس": "archspec.cpu.microarchitecture.coerce_target_names",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور": "archspec.cpu.microarchitecture.Microarchitecture",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_إلى_قاموس": "archspec.cpu.microarchitecture.Microarchitecture.to_dict",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_تري": "archspec.cpu.microarchitecture.Microarchitecture.tree",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_فروم_قاموس": "archspec.cpu.microarchitecture.Microarchitecture.from_dict",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ميكرورتشيتيكتور_وبتيميزاتيون_أعلام": "archspec.cpu.microarchitecture.Microarchitecture.optimization_flags",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ونسوبورتيد_ميكرورتشيتيكتور": "archspec.cpu.microarchitecture.UnsupportedMicroarchitecture",
    "ارتشسبيك_كبو_ميكرورتشيتيكتور_ينفاليد_كومبيلير_فيرسيون": "archspec.cpu.microarchitecture.InvalidCompilerVersion",
    "ارتشسبيك_كلي_كبو": "archspec.cli.cpu",
    "ارتشسبيك_كلي_مين": "archspec.cli.main",
}

ARCHSPEC_CONSTS = {
    "ارتشسبيك_كبو_ديتيكت_PPC64": "archspec.cpu.detect.PPC64",
    "ارتشسبيك_كبو_ديتيكت_X86_64": "archspec.cpu.detect.X86_64",
    "ارتشسبيك_كبو_ديتيكت_ارتش64": "archspec.cpu.detect.AARCH64",
    "ارتشسبيك_كبو_ديتيكت_بك64ل": "archspec.cpu.detect.PPC64LE",
    "ارتشسبيك_كبو_ديتيكت_ريسكف64": "archspec.cpu.detect.RISCV64",
    "ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_BRAND_نص": "archspec.cpu.detect.MACHDEP_CPU_BRAND_STRING",
    "ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_LEAF7_فيتوريس": "archspec.cpu.detect.MACHDEP_CPU_LEAF7_FEATURES",
    "ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_فيتوريس": "archspec.cpu.detect.MACHDEP_CPU_FEATURES",
    "ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_فيندور": "archspec.cpu.detect.MACHDEP_CPU_VENDOR",
    "ارتشسبيك_كبو_ديتيكت_ماتشديب_CPU_يكستفيتوريس": "archspec.cpu.detect.MACHDEP_CPU_EXTFEATURES",
    "ارتشسبيك_كبو_ستشيما_DIR_FROM_ينفيرونمينت": "archspec.cpu.schema.DIR_FROM_ENVIRONMENT",
    "ارتشسبيك_كبو_ستشيما_يكستينسيون_DIR_FROM_ينفيرونمينت": "archspec.cpu.schema.EXTENSION_DIR_FROM_ENVIRONMENT",
}

IMPORT_MODULES = ['archspec', 'archspec.cli', 'archspec.cpu.alias', 'archspec.cpu.detect', 'archspec.cpu.microarchitecture', 'archspec.cpu.schema']
IMPORT_CHECK = r"(?<![\w.])(?:archspec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCHSPEC_HELP = [
    "# archspec - مكتبة archspec للغة APL",
]

_ARCHSPEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _archspec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCHSPEC_CONSTS:
        return ARCHSPEC_CONSTS[word]
    if word in ARCHSPEC_FUNCS:
        return ARCHSPEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCHSPEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCHSPEC_TOKEN.sub(_archspec_replace, text)
