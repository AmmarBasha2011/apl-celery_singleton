"""مولّد تلقائياً — مكتبة celery_singleton لـ APL.

مكتبة celery_singleton للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية celery_singleton، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CELERY_SINGLETON_FUNCS = {
    "سيليري_سينجليتون_إعداد_إعداد": "celery_singleton.config.Config",
    "سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند": "celery_singleton.backends.base.BaseBackend",
    "سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_امسح": "celery_singleton.backends.base.BaseBackend.clear",
    "سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_جلب": "celery_singleton.backends.base.BaseBackend.get",
    "سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_قفل": "celery_singleton.backends.base.BaseBackend.lock",
    "سيليري_سينجليتون_باكيندس_أساس_أساس_باكيند_ونلوك": "celery_singleton.backends.base.BaseBackend.unlock",
    "سيليري_سينجليتون_باكيندس_جلب_باكيند": "celery_singleton.backends.get_backend",
    "سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند": "celery_singleton.backends.redis.RedisBackend",
    "سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_امسح": "celery_singleton.backends.redis.RedisBackend.clear",
    "سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_جلب": "celery_singleton.backends.redis.RedisBackend.get",
    "سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_قفل": "celery_singleton.backends.redis.RedisBackend.lock",
    "سيليري_سينجليتون_باكيندس_ريديس_ريديس_باكيند_ونلوك": "celery_singleton.backends.redis.RedisBackend.unlock",
    "سيليري_سينجليتون_سينجليتون_امسح_لوكس": "celery_singleton.singleton.clear_locks",
    "سيليري_سينجليتون_سينجليتون_سينجليتون": "celery_singleton.singleton.Singleton",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_ابلي_اسينك": "celery_singleton.singleton.Singleton.apply_async",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_اكوير_قفل": "celery_singleton.singleton.Singleton.aquire_lock",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_جلب_يكسيستينج_تاسك_يد": "celery_singleton.singleton.Singleton.get_existing_task_id",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_جينيرات_قفل": "celery_singleton.singleton.Singleton.generate_lock",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_ريليس_قفل": "celery_singleton.singleton.Singleton.release_lock",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_عند_دوبليكات": "celery_singleton.singleton.Singleton.on_duplicate",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_عند_سوكسيس": "celery_singleton.singleton.Singleton.on_success",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_عند_فيلور": "celery_singleton.singleton.Singleton.on_failure",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_قفل_اند_شغّل": "celery_singleton.singleton.Singleton.lock_and_run",
    "سيليري_سينجليتون_سينجليتون_سينجليتون_ونلوك": "celery_singleton.singleton.Singleton.unlock",
    "سيليري_سينجليتون_وتيل_جينيرات_قفل": "celery_singleton.util.generate_lock",
    "سيليري_سينجليتون_يكسيبتيونس_دوبليكات_تاسك_خطأ": "celery_singleton.exceptions.DuplicateTaskError",
    "سيليري_سينجليتون_يكسيبتيونس_سيليري_سينجليتون_استثناء": "celery_singleton.exceptions.CelerySingletonException",
}

CELERY_SINGLETON_CONSTS = {
}

IMPORT_MODULES = ['celery_singleton', 'celery_singleton.backends', 'celery_singleton.backends.base', 'celery_singleton.backends.redis', 'celery_singleton.config', 'celery_singleton.exceptions', 'celery_singleton.singleton', 'celery_singleton.util']
IMPORT_CHECK = r"(?<![\w.])(?:celery_singleton)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CELERY_SINGLETON_HELP = [
    "# celery_singleton - مكتبة celery_singleton للغة APL",
]

_CELERY_SINGLETON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _celery_singleton_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CELERY_SINGLETON_CONSTS:
        return CELERY_SINGLETON_CONSTS[word]
    if word in CELERY_SINGLETON_FUNCS:
        return CELERY_SINGLETON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CELERY_SINGLETON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CELERY_SINGLETON_TOKEN.sub(_celery_singleton_replace, text)
