Last updated: 2026-12-05

# مكتبة python_redis_cache للغة APL

مكتبة redis_cache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redis_cache`.

## التثبيت

```
عمار مكتبة تحميل python_redis_cache
```

أو من داخل مشروعك:

```apl
استورد redis_cache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redis_cache`، فلازم تكون متسطبة:

```
pip install python-redis-cache
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريديس_ذاكرة_مؤقتة_تشونكس` | `redis_cache.chunks` | دالة |
| `ريديس_ذاكرة_مؤقتة_جلب_ارجس` | `redis_cache.get_args` | دالة |
| `ريديس_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة_لوا_فن` | `redis_cache.get_cache_lua_fn` | دالة |
| `ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف` | `redis_cache.CacheDecorator` | دالة |
| `ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب_فول_بريفيكس` | `redis_cache.CacheDecorator.get_full_prefix` | دالة |
| `ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_جلب_مفتاح` | `redis_cache.CacheDecorator.get_key` | دالة |
| `ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_ينفاليدات` | `redis_cache.CacheDecorator.invalidate` | دالة |
| `ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مزخرف_ينفاليدات_كل` | `redis_cache.CacheDecorator.invalidate_all` | دالة |
| `ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة` | `redis_cache.RedisCache` | دالة |
| `ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `redis_cache.RedisCache.cache` | دالة |
| `ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_مجيت` | `redis_cache.RedisCache.mget` | دالة |
| `ريديس_ذاكرة_مؤقتة_كومباكت_فرّغ` | `redis_cache.compact_dump` | دالة |
