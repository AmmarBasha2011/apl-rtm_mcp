"""مولّد تلقائياً — مكتبة rtm_mcp لـ APL.

مكتبة rtm_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rtm_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RTM_MCP_FUNCS = {
    "رتم_مكب_أنواع_RTM_تاج": "rtm_mcp.types.RTMTag",
    "رتم_مكب_أنواع_RTM_تاسك": "rtm_mcp.types.RTMTask",
    "رتم_مكب_أنواع_RTM_جمّع": "rtm_mcp.types.RTMGroup",
    "رتم_مكب_أنواع_RTM_ريسبونس": "rtm_mcp.types.RTMResponse",
    "رتم_مكب_أنواع_RTM_سيتينجس": "rtm_mcp.types.RTMSettings",
    "رتم_مكب_أنواع_RTM_قائمة": "rtm_mcp.types.RTMList",
    "رتم_مكب_أنواع_RTM_كونتاكت": "rtm_mcp.types.RTMContact",
    "رتم_مكب_أنواع_RTM_لوكاتيون": "rtm_mcp.types.RTMLocation",
    "رتم_مكب_أنواع_RTM_نوت": "rtm_mcp.types.RTMNote",
    "رتم_مكب_أنواع_تاسك_يدينتيفير": "rtm_mcp.types.TaskIdentifier",
    "رتم_مكب_أنواع_ريسبونس_ميتاداتا": "rtm_mcp.types.ResponseMetadata",
    "رتم_مكب_إعداد_RTM_إعداد": "rtm_mcp.config.RTMConfig",
    "رتم_مكب_إعداد_RTM_إعداد_حمّل": "rtm_mcp.config.RTMConfig.load",
    "رتم_مكب_إعداد_RTM_إعداد_ساف": "rtm_mcp.config.RTMConfig.save",
    "رتم_مكب_إعداد_RTM_إعداد_هل_كونفيجوريد": "rtm_mcp.config.RTMConfig.is_configured",
    "رتم_مكب_تولس_تاسكس_ريجيستير_تاسك_تولس": "rtm_mcp.tools.tasks.register_task_tools",
    "رتم_مكب_تولس_ليستس_ريجيستير_قائمة_تولس": "rtm_mcp.tools.lists.register_list_tools",
    "رتم_مكب_تولس_نوتيس_ريجيستير_نوت_تولس": "rtm_mcp.tools.notes.register_note_tools",
    "رتم_مكب_تولس_وتيليتيس_ريجيستير_وتيليتي_تولس": "rtm_mcp.tools.utilities.register_utility_tools",
    "رتم_مكب_ريسبونس_بويلدير_بارس_تاسكس_ريسبونس": "rtm_mcp.response_builder.parse_tasks_response",
    "رتم_مكب_ريسبونس_بويلدير_بارس_ليستس_ريسبونس": "rtm_mcp.response_builder.parse_lists_response",
    "رتم_مكب_ريسبونس_بويلدير_بريوريتي_إلى_كود": "rtm_mcp.response_builder.priority_to_code",
    "رتم_مكب_ريسبونس_بويلدير_بويلد_ريسبونس": "rtm_mcp.response_builder.build_response",
    "رتم_مكب_ريسبونس_بويلدير_جلب_ترانساكتيون_يد": "rtm_mcp.response_builder.get_transaction_id",
    "رتم_مكب_ريسبونس_بويلدير_فورمات_تاسك": "rtm_mcp.response_builder.format_task",
    "رتم_مكب_ريسبونس_بويلدير_فورمات_قائمة": "rtm_mcp.response_builder.format_list",
    "رتم_مكب_سكريبتس_سيتوب_اوث_برينت_ستيب": "rtm_mcp.scripts.setup_auth.print_step",
    "رتم_مكب_سكريبتس_سيتوب_اوث_برينت_هيدير": "rtm_mcp.scripts.setup_auth.print_header",
    "رتم_مكب_سكريبتس_سيتوب_اوث_شغّل_سيتوب": "rtm_mcp.scripts.setup_auth.run_setup",
    "رتم_مكب_سكريبتس_سيتوب_اوث_مين": "rtm_mcp.scripts.setup_auth.main",
    "رتم_مكب_سيرفير_جلب_كلينت": "rtm_mcp.server.get_client",
    "رتم_مكب_سيرفير_ليفيسبان": "rtm_mcp.server.lifespan",
    "رتم_مكب_سيرفير_مين": "rtm_mcp.server.main",
    "رتم_مكب_كلينت_RTM_اوث_فلو": "rtm_mcp.client.RTMAuthFlow",
    "رتم_مكب_كلينت_RTM_اوث_فلو_جلب_اوث_ورل": "rtm_mcp.client.RTMAuthFlow.get_auth_url",
    "رتم_مكب_كلينت_RTM_اوث_فلو_جلب_توكين": "rtm_mcp.client.RTMAuthFlow.get_token",
    "رتم_مكب_كلينت_RTM_اوث_فلو_جلب_فروب": "rtm_mcp.client.RTMAuthFlow.get_frob",
    "رتم_مكب_كلينت_RTM_كلينت": "rtm_mcp.client.RTMClient",
    "رتم_مكب_كلينت_RTM_كلينت_أغلق": "rtm_mcp.client.RTMClient.close",
    "رتم_مكب_كلينت_RTM_كلينت_استدعاء": "rtm_mcp.client.RTMClient.call",
    "رتم_مكب_كلينت_RTM_كلينت_تشيك_توكين": "rtm_mcp.client.RTMClient.check_token",
    "رتم_مكب_كلينت_RTM_كلينت_تيست_يتشو": "rtm_mcp.client.RTMClient.test_echo",
    "رتم_مكب_كلينت_RTM_كلينت_جلب_تيميلين": "rtm_mcp.client.RTMClient.get_timeline",
    "رتم_مكب_يكسيبتيونس_RTM_اوث_خطأ": "rtm_mcp.exceptions.RTMAuthError",
    "رتم_مكب_يكسيبتيونس_RTM_خطأ": "rtm_mcp.exceptions.RTMError",
    "رتم_مكب_يكسيبتيونس_RTM_فاليداتيون_خطأ": "rtm_mcp.exceptions.RTMValidationError",
    "رتم_مكب_يكسيبتيونس_RTM_معدل_حد_خطأ": "rtm_mcp.exceptions.RTMRateLimitError",
    "رتم_مكب_يكسيبتيونس_RTM_نوت_فاوند_خطأ": "rtm_mcp.exceptions.RTMNotFoundError",
    "رتم_مكب_يكسيبتيونس_RTM_نيتورك_خطأ": "rtm_mcp.exceptions.RTMNetworkError",
    "رتم_مكب_يكسيبتيونس_ريس_فور_خطأ": "rtm_mcp.exceptions.raise_for_error",
}

RTM_MCP_CONSTS = {
    "رتم_مكب_إعداد_RTM_API_URL": "rtm_mcp.config.RTM_API_URL",
    "رتم_مكب_إعداد_RTM_AUTH_URL": "rtm_mcp.config.RTM_AUTH_URL",
    "رتم_مكب_كلينت_RTM_API_URL": "rtm_mcp.client.RTM_API_URL",
}

IMPORT_MODULES = ['rtm_mcp', 'rtm_mcp.client', 'rtm_mcp.config', 'rtm_mcp.exceptions', 'rtm_mcp.response_builder', 'rtm_mcp.scripts.setup_auth', 'rtm_mcp.server', 'rtm_mcp.tools.lists', 'rtm_mcp.tools.notes', 'rtm_mcp.tools.tasks', 'rtm_mcp.tools.utilities', 'rtm_mcp.types']
IMPORT_CHECK = r"(?<![\w.])(?:rtm_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RTM_MCP_HELP = [
    "# rtm_mcp - مكتبة rtm_mcp للغة APL",
]

_RTM_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rtm_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RTM_MCP_CONSTS:
        return RTM_MCP_CONSTS[word]
    if word in RTM_MCP_FUNCS:
        return RTM_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RTM_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RTM_MCP_TOKEN.sub(_rtm_mcp_replace, text)
