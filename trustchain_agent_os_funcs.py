"""مولّد تلقائياً — مكتبة trustchain_agent_os لـ APL.

مكتبة agent_os للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية agent_os، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRUSTCHAIN_AGENT_OS_FUNCS = {
    "اجينت_وس_اجينت_تروست_اجينت": "agent_os.agent.TrustAgent",
    "اجينت_وس_اجينت_تروست_اجينت_اس_مكب_سيرفير": "agent_os.agent.TrustAgent.as_mcp_server",
    "اجينت_وس_اجينت_تروست_اجينت_استدعاء_ريموت_سيرفيك": "agent_os.agent.TrustAgent.call_remote_service",
    "اجينت_وس_اجينت_تروست_اجينت_استدعاء_سيرفيك": "agent_os.agent.TrustAgent.call_service",
    "اجينت_وس_اجينت_تروست_اجينت_تشيك_تروست": "agent_os.agent.TrustAgent.check_trust",
    "اجينت_وس_اجينت_تروست_اجينت_سلسلة_ينتيجريتي": "agent_os.agent.TrustAgent.chain_integrity",
    "اجينت_وس_اجينت_تروست_اجينت_سيرفيك": "agent_os.agent.TrustAgent.service",
    "اجينت_وس_اجينت_تروست_اجينت_هاندل_سيرفيك_استدعاء": "agent_os.agent.TrustAgent.handle_service_call",
    "اجينت_وس_اجينت_تروست_اجينت_واولد_اكسيبت": "agent_os.agent.TrustAgent.would_accept",
    "اجينت_وس_ديكوراتورس_تروست_جات": "agent_os.decorators.trust_gate",
    "اجينت_وس_ديكوراتورس_تروست_جات_خطأ": "agent_os.decorators.TrustGateError",
    "اجينت_وس_ديكوراتورس_ريكورد_ينتيراكتيون": "agent_os.decorators.record_interaction",
    "اجينت_وس_كونتيكست_تروست_كونتيكست": "agent_os.context.TrustContext",
    "اجينت_وس_كونتيكست_تروست_كونتيكست_إنشاء": "agent_os.context.TrustContext.create",
    "اجينت_وس_كونتيكست_تروست_كونتيكست_تشيك_تروست": "agent_os.context.TrustContext.check_trust",
}

TRUSTCHAIN_AGENT_OS_CONSTS = {
}

IMPORT_MODULES = ['agent_os', 'agent_os.agent', 'agent_os.context', 'agent_os.decorators']
IMPORT_CHECK = r"(?<![\w.])(?:agent_os)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRUSTCHAIN_AGENT_OS_HELP = [
    "# trustchain_agent_os - مكتبة agent_os للغة APL",
]

_TRUSTCHAIN_AGENT_OS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trustchain_agent_os_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRUSTCHAIN_AGENT_OS_CONSTS:
        return TRUSTCHAIN_AGENT_OS_CONSTS[word]
    if word in TRUSTCHAIN_AGENT_OS_FUNCS:
        return TRUSTCHAIN_AGENT_OS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRUSTCHAIN_AGENT_OS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRUSTCHAIN_AGENT_OS_TOKEN.sub(_trustchain_agent_os_replace, text)
