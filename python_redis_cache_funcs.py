"""مولّد تلقائياً — مكتبة python_redis_cache لـ APL.

مكتبة redis_cache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redis_cache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_REDIS_CACHE_FUNCS = {
    "ريديس_ذاكرة_مؤقتة_تشونكس": "redis_cache.chunks",
    "ريديس_ذاكرة_مؤقتة_جلب_ارجس": "redis_cache.get_args",
    "ريديس_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_لوا_فن": "redis_cache.get_cache_lua_fn",
    "ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف": "redis_cache.CacheDecorator",
    "ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب_فول_بريفيكس": "redis_cache.CacheDecorator.get_full_prefix",
    "ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب_مفتاح": "redis_cache.CacheDecorator.get_key",
    "ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_ينفاليدات": "redis_cache.CacheDecorator.invalidate",
    "ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_ينفاليدات_كل": "redis_cache.CacheDecorator.invalidate_all",
    "ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة": "redis_cache.RedisCache",
    "ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "redis_cache.RedisCache.cache",
    "ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_مجيت": "redis_cache.RedisCache.mget",
    "ريديس_ذاكرة_مؤقتة_كومباكت_فرّغ": "redis_cache.compact_dump",
}

PYTHON_REDIS_CACHE_CONSTS = {
}

IMPORT_MODULES = ['redis_cache']
IMPORT_CHECK = r"(?<![\w.])(?:redis_cache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_REDIS_CACHE_HELP = [
    "# python_redis_cache - مكتبة redis_cache للغة APL",
]

_PYTHON_REDIS_CACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_redis_cache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_REDIS_CACHE_CONSTS:
        return PYTHON_REDIS_CACHE_CONSTS[word]
    if word in PYTHON_REDIS_CACHE_FUNCS:
        return PYTHON_REDIS_CACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_REDIS_CACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_REDIS_CACHE_TOKEN.sub(_python_redis_cache_replace, text)
