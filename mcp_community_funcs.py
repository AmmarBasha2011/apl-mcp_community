"""مولّد تلقائياً — مكتبة mcp_community لـ APL.

مكتبة mcp_community للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_community، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_COMMUNITY_FUNCS = {
    "مكب_كومونيتي_سيرفيرس_كالكولاتور_أضف": "mcp_community.servers.calculator.add",
    "مكب_كومونيتي_سيرفيرس_كالكولاتور_ديفيد": "mcp_community.servers.calculator.divide",
    "مكب_كومونيتي_سيرفيرس_كالكولاتور_سوبتراكت": "mcp_community.servers.calculator.subtract",
    "مكب_كومونيتي_سيرفيرس_كالكولاتور_مولتيبلي": "mcp_community.servers.calculator.multiply",
    "مكب_كومونيتي_شغّل_شغّل_مكب": "mcp_community.run.run_mcp",
    "مكب_كومونيتي_شغّل_شغّل_مكب_اسينك": "mcp_community.run.run_mcp_async",
    "مكب_كومونيتي_شغّل_مكب_كلينت": "mcp_community.run.mcp_client",
    "مكب_كومونيتي_كلي_كوماندس_بوت_استدعاء": "mcp_community.cli.commands.bot.call",
    "مكب_كومونيتي_كلي_كوماندس_بوت_استدعاء_تولس": "mcp_community.cli.commands.bot.call_tools",
    "مكب_كومونيتي_كلي_كوماندس_بوت_بوت_كوماند": "mcp_community.cli.commands.bot.bot_command",
    "مكب_كومونيتي_كلي_كوماندس_بوت_سيرفير_بروسيس_تارجيت": "mcp_community.cli.commands.bot.server_process_target",
    "مكب_كومونيتي_كلي_كوماندس_بوت_شغّل_بوت": "mcp_community.cli.commands.bot.run_bot",
    "مكب_كومونيتي_كلي_كوماندس_بوت_شغّل_سيرفير_ين_بروسيس": "mcp_community.cli.commands.bot.run_server_in_process",
    "مكب_كومونيتي_كلي_كوماندس_بوت_كوليكت_كونتينت_اند_تول_كالس": "mcp_community.cli.commands.bot.collect_content_and_tool_calls",
    "مكب_كومونيتي_كلي_كوماندس_بوت_كومبينيد_سيسيون": "mcp_community.cli.commands.bot.CombinedSession",
    "مكب_كومونيتي_كلي_كوماندس_بوت_كومبينيد_سيسيون_استدعاء_تول": "mcp_community.cli.commands.bot.CombinedSession.call_tool",
    "مكب_كومونيتي_كلي_كوماندس_بوت_كومبينيد_سيسيون_قائمة_كل_تولس": "mcp_community.cli.commands.bot.CombinedSession.list_all_tools",
    "مكب_كومونيتي_كلي_كوماندس_بوت_لوب": "mcp_community.cli.commands.bot.loop",
    "مكب_كومونيتي_كلي_كوماندس_بوت_مين": "mcp_community.cli.commands.bot.main",
}

MCP_COMMUNITY_CONSTS = {
}

IMPORT_MODULES = ['mcp_community', 'mcp_community.cli.commands.bot', 'mcp_community.run', 'mcp_community.servers.calculator']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_community)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_COMMUNITY_HELP = [
    "# mcp_community - مكتبة mcp_community للغة APL",
]

_MCP_COMMUNITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_community_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_COMMUNITY_CONSTS:
        return MCP_COMMUNITY_CONSTS[word]
    if word in MCP_COMMUNITY_FUNCS:
        return MCP_COMMUNITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_COMMUNITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_COMMUNITY_TOKEN.sub(_mcp_community_replace, text)
