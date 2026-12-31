"""مولّد تلقائياً — مكتبة cogstack_model_gateway_client لـ APL.

مكتبة cogstack_model_gateway_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cogstack_model_gateway_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COGSTACK_MODEL_GATEWAY_CLIENT_FUNCS = {
    "مكتبة_كلينت_جاتيوي_كلينت": "cogstack_model_gateway_client.client.GatewayClient",
    "مكتبة_كلينت_جاتيوي_كلينت_إنشاء_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClient.create_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_احذف_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClient.delete_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_احذف_موديل": "cogstack_model_gateway_client.client.GatewayClient.remove_model",
    "مكتبة_كلينت_جاتيوي_كلينت_انتظار_فور_تاسك": "cogstack_model_gateway_client.client.GatewayClient.wait_for_task",
    "مكتبة_كلينت_جاتيوي_كلينت_بروسيس": "cogstack_model_gateway_client.client.GatewayClient.process",
    "مكتبة_كلينت_جاتيوي_كلينت_بروسيس_بولك": "cogstack_model_gateway_client.client.GatewayClient.process_bulk",
    "مكتبة_كلينت_جاتيوي_كلينت_ترين_سوبيرفيسيد": "cogstack_model_gateway_client.client.GatewayClient.train_supervised",
    "مكتبة_كلينت_جاتيوي_كلينت_ترين_ونسوبيرفيسيد": "cogstack_model_gateway_client.client.GatewayClient.train_unsupervised",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن": "cogstack_model_gateway_client.client.GatewayClientSync",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_إنشاء_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClientSync.create_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_احذف_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClientSync.delete_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_احذف_موديل": "cogstack_model_gateway_client.client.GatewayClientSync.remove_model",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_انتظار_فور_تاسك": "cogstack_model_gateway_client.client.GatewayClientSync.wait_for_task",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_بروسيس": "cogstack_model_gateway_client.client.GatewayClientSync.process",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_بروسيس_بولك": "cogstack_model_gateway_client.client.GatewayClientSync.process_bulk",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_ترين_سوبيرفيسيد": "cogstack_model_gateway_client.client.GatewayClientSync.train_supervised",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_ترين_ونسوبيرفيسيد": "cogstack_model_gateway_client.client.GatewayClientSync.train_unsupervised",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_جلب_تاسك": "cogstack_model_gateway_client.client.GatewayClientSync.get_task",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_جلب_تاسك_نتيجة": "cogstack_model_gateway_client.client.GatewayClientSync.get_task_result",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_جلب_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClientSync.get_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_جلب_عند_ديماند_إعداد_هيستوري": "cogstack_model_gateway_client.client.GatewayClientSync.get_on_demand_config_history",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_جلب_موديل": "cogstack_model_gateway_client.client.GatewayClientSync.get_model",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_جلب_موديل_معلومات": "cogstack_model_gateway_client.client.GatewayClientSync.get_model_info",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_جلب_موديلس": "cogstack_model_gateway_client.client.GatewayClientSync.get_models",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_حدّث_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClientSync.update_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_ديبلوي_موديل": "cogstack_model_gateway_client.client.GatewayClientSync.deploy_model",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_ريداكت": "cogstack_model_gateway_client.client.GatewayClientSync.redact",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_سوبميت_تاسك": "cogstack_model_gateway_client.client.GatewayClientSync.submit_task",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_قائمة_عند_ديماند_كونفيجس": "cogstack_model_gateway_client.client.GatewayClientSync.list_on_demand_configs",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_هل_هيلثي": "cogstack_model_gateway_client.client.GatewayClientSync.is_healthy",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_هيلث_تشيك": "cogstack_model_gateway_client.client.GatewayClientSync.health_check",
    "مكتبة_كلينت_جاتيوي_كلينت_تزامن_ينابل_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClientSync.enable_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_جلب_تاسك": "cogstack_model_gateway_client.client.GatewayClient.get_task",
    "مكتبة_كلينت_جاتيوي_كلينت_جلب_تاسك_نتيجة": "cogstack_model_gateway_client.client.GatewayClient.get_task_result",
    "مكتبة_كلينت_جاتيوي_كلينت_جلب_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClient.get_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_جلب_عند_ديماند_إعداد_هيستوري": "cogstack_model_gateway_client.client.GatewayClient.get_on_demand_config_history",
    "مكتبة_كلينت_جاتيوي_كلينت_جلب_موديل": "cogstack_model_gateway_client.client.GatewayClient.get_model",
    "مكتبة_كلينت_جاتيوي_كلينت_جلب_موديل_معلومات": "cogstack_model_gateway_client.client.GatewayClient.get_model_info",
    "مكتبة_كلينت_جاتيوي_كلينت_جلب_موديلس": "cogstack_model_gateway_client.client.GatewayClient.get_models",
    "مكتبة_كلينت_جاتيوي_كلينت_حدّث_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClient.update_on_demand_config",
    "مكتبة_كلينت_جاتيوي_كلينت_ديبلوي_موديل": "cogstack_model_gateway_client.client.GatewayClient.deploy_model",
    "مكتبة_كلينت_جاتيوي_كلينت_ريداكت": "cogstack_model_gateway_client.client.GatewayClient.redact",
    "مكتبة_كلينت_جاتيوي_كلينت_ريكوير_كلينت": "cogstack_model_gateway_client.client.GatewayClient.require_client",
    "مكتبة_كلينت_جاتيوي_كلينت_سوبميت_تاسك": "cogstack_model_gateway_client.client.GatewayClient.submit_task",
    "مكتبة_كلينت_جاتيوي_كلينت_قائمة_عند_ديماند_كونفيجس": "cogstack_model_gateway_client.client.GatewayClient.list_on_demand_configs",
    "مكتبة_كلينت_جاتيوي_كلينت_هل_هيلثي": "cogstack_model_gateway_client.client.GatewayClient.is_healthy",
    "مكتبة_كلينت_جاتيوي_كلينت_هيلث_تشيك": "cogstack_model_gateway_client.client.GatewayClient.health_check",
    "مكتبة_كلينت_جاتيوي_كلينت_ينابل_عند_ديماند_إعداد": "cogstack_model_gateway_client.client.GatewayClient.enable_on_demand_config",
    "مكتبة_يكسيبتيونس_تاسك_فيليد_خطأ": "cogstack_model_gateway_client.exceptions.TaskFailedError",
    "مكتبة_يكسيبتيونس_هل_نيتورك_خطأ": "cogstack_model_gateway_client.exceptions.is_network_error",
}

COGSTACK_MODEL_GATEWAY_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['cogstack_model_gateway_client', 'cogstack_model_gateway_client.client', 'cogstack_model_gateway_client.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:cogstack_model_gateway_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COGSTACK_MODEL_GATEWAY_CLIENT_HELP = [
    "# cogstack_model_gateway_client - مكتبة cogstack_model_gateway_client للغة APL",
]

_COGSTACK_MODEL_GATEWAY_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cogstack_model_gateway_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COGSTACK_MODEL_GATEWAY_CLIENT_CONSTS:
        return COGSTACK_MODEL_GATEWAY_CLIENT_CONSTS[word]
    if word in COGSTACK_MODEL_GATEWAY_CLIENT_FUNCS:
        return COGSTACK_MODEL_GATEWAY_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COGSTACK_MODEL_GATEWAY_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COGSTACK_MODEL_GATEWAY_CLIENT_TOKEN.sub(_cogstack_model_gateway_client_replace, text)
