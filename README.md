# مكتبة celery_singleton للغة APL

مكتبة celery_singleton للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `celery_singleton`.

## التثبيت

```
عمار مكتبة تحميل celery_singleton
```

أو من داخل مشروعك:

```apl
استورد celery_singleton
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `celery_singleton`، فلازم تكون متسطبة:

```
pip install celery-singleton
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيليري_سينجليتون_إعداد_إعداد` | `celery_singleton.config.Config` | دالة |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند` | `celery_singleton.backends.base.BaseBackend` | دالة |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_امسح` | `celery_singleton.backends.base.BaseBackend.clear` | دالة |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_جلب` | `celery_singleton.backends.base.BaseBackend.get` | دالة |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_قفل` | `celery_singleton.backends.base.BaseBackend.lock` | دالة |
| `سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_ونلوك` | `celery_singleton.backends.base.BaseBackend.unlock` | دالة |
| `سيليري_سينجليتون_باكيندس_جلب_باكيند` | `celery_singleton.backends.get_backend` | دالة |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند` | `celery_singleton.backends.redis.RedisBackend` | دالة |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_امسح` | `celery_singleton.backends.redis.RedisBackend.clear` | دالة |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_جلب` | `celery_singleton.backends.redis.RedisBackend.get` | دالة |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_قفل` | `celery_singleton.backends.redis.RedisBackend.lock` | دالة |
| `سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_ونلوك` | `celery_singleton.backends.redis.RedisBackend.unlock` | دالة |
| `سيليري_سينجليتون_سينجليتون_امسح_لوكس` | `celery_singleton.singleton.clear_locks` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون` | `celery_singleton.singleton.Singleton` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_ابلي_اسينك` | `celery_singleton.singleton.Singleton.apply_async` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_اكوير_قفل` | `celery_singleton.singleton.Singleton.aquire_lock` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_جلب_يكسيستينج_تاسك_يد` | `celery_singleton.singleton.Singleton.get_existing_task_id` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_جينيرات_قفل` | `celery_singleton.singleton.Singleton.generate_lock` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_ريليس_قفل` | `celery_singleton.singleton.Singleton.release_lock` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_عند_دوبليكات` | `celery_singleton.singleton.Singleton.on_duplicate` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_عند_سوكسيس` | `celery_singleton.singleton.Singleton.on_success` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_عند_فيلور` | `celery_singleton.singleton.Singleton.on_failure` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_قفل_اند_شغّل` | `celery_singleton.singleton.Singleton.lock_and_run` | دالة |
| `سيليري_سينجليتون_سينجليتون_سينجليتون_ونلوك` | `celery_singleton.singleton.Singleton.unlock` | دالة |
| `سيليري_سينجليتون_وتيل_جينيرات_قفل` | `celery_singleton.util.generate_lock` | دالة |
| `سيليري_سينجليتون_يكسيبتيونس_دوبليكات_تاسك_خطأ` | `celery_singleton.exceptions.DuplicateTaskError` | دالة |
| `سيليري_سينجليتون_يكسيبتيونس_سيليري_سينجليتون_استثناء` | `celery_singleton.exceptions.CelerySingletonException` | دالة |
