"""مولّد تلقائياً — مكتبة pytest_rabbitmq لـ APL.

مكتبة pytest_rabbitmq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_rabbitmq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RABBITMQ_FUNCS = {
    "بيتيست_رابيتمق_إعداد_جلب_إعداد": "pytest_rabbitmq.config.get_config",
    "بيتيست_رابيتمق_إعداد_رابيت_MQ_إعداد": "pytest_rabbitmq.config.RabbitMQConfig",
    "بيتيست_رابيتمق_بلوجين_بيتيست_ادوبتيون": "pytest_rabbitmq.plugin.pytest_addoption",
    "بيتيست_رابيتمق_فاكتوريس_بروسيس_رابيتمق_بروك": "pytest_rabbitmq.factories.process.rabbitmq_proc",
    "بيتيست_رابيتمق_فاكتوريس_كلينت_امسح_رابيتمق": "pytest_rabbitmq.factories.client.clear_rabbitmq",
    "بيتيست_رابيتمق_فاكتوريس_كلينت_رابيتمق": "pytest_rabbitmq.factories.client.rabbitmq",
    "بيتيست_رابيتمق_فاكتوريس_يكسيكوتور_رابيت_مق_يكسيكوتور": "pytest_rabbitmq.factories.executor.RabbitMqExecutor",
    "بيتيست_رابيتمق_فاكتوريس_يكسيكوتور_رابيت_مق_يكسيكوتور_رابيتكتل_اوتبوت": "pytest_rabbitmq.factories.executor.RabbitMqExecutor.rabbitctl_output",
    "بيتيست_رابيتمق_فاكتوريس_يكسيكوتور_رابيت_مق_يكسيكوتور_قائمة_كويويس": "pytest_rabbitmq.factories.executor.RabbitMqExecutor.list_queues",
    "بيتيست_رابيتمق_فاكتوريس_يكسيكوتور_رابيت_مق_يكسيكوتور_قائمة_يكستشانجيس": "pytest_rabbitmq.factories.executor.RabbitMqExecutor.list_exchanges",
}

PYTEST_RABBITMQ_CONSTS = {
}

IMPORT_MODULES = ['pytest_rabbitmq', 'pytest_rabbitmq.config', 'pytest_rabbitmq.factories.client', 'pytest_rabbitmq.factories.executor', 'pytest_rabbitmq.factories.process', 'pytest_rabbitmq.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_rabbitmq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RABBITMQ_HELP = [
    "# pytest_rabbitmq - مكتبة pytest_rabbitmq للغة APL",
]

_PYTEST_RABBITMQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_rabbitmq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RABBITMQ_CONSTS:
        return PYTEST_RABBITMQ_CONSTS[word]
    if word in PYTEST_RABBITMQ_FUNCS:
        return PYTEST_RABBITMQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RABBITMQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RABBITMQ_TOKEN.sub(_pytest_rabbitmq_replace, text)
