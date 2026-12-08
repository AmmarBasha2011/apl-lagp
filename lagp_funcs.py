"""مولّد تلقائياً — مكتبة lagp لـ APL.

مكتبة lagp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lagp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAGP_FUNCS = {
    "لاجب_سيرفير_O_اوث_رد_نداء_هاندلير": "lagp.server.OAuthCallbackHandler",
    "لاجب_سيرفير_O_اوث_رد_نداء_هاندلير_دو_GET": "lagp.server.OAuthCallbackHandler.do_GET",
    "لاجب_سيرفير_O_اوث_رد_نداء_هاندلير_يكستشانج_كود": "lagp.server.OAuthCallbackHandler.exchange_code",
    "لاجب_سيرفير_اوث_رد_نداء": "lagp.server.auth_callback",
    "لاجب_سيرفير_بدء_رد_نداء_سيرفير": "lagp.server.start_callback_server",
    "لاجب_سيرفير_بروكسي_كل": "lagp.server.proxy_all",
    "لاجب_سيرفير_بروكسي_كوديكس_ريكويست": "lagp.server.proxy_codex_request",
    "لاجب_سيرفير_برينت_ستارتوب_بانير": "lagp.server.print_startup_banner",
    "لاجب_سيرفير_تشيك_ابي_مفتاح": "lagp.server.check_api_key",
    "لاجب_سيرفير_جلب_اوث_ملف": "lagp.server.get_auth_file",
    "لاجب_سيرفير_جلب_فاليد_توكين": "lagp.server.get_valid_token",
    "لاجب_سيرفير_جينيرات_بك": "lagp.server.generate_pkce",
    "لاجب_سيرفير_حمّل_توكينس": "lagp.server.load_tokens",
    "لاجب_سيرفير_ريسولف_كوديكس_موديل": "lagp.server.resolve_codex_model",
    "لاجب_سيرفير_ريسيف_تزامن_توكينس": "lagp.server.receive_sync_tokens",
    "لاجب_سيرفير_ريفريش_اكسيس_توكين": "lagp.server.refresh_access_token",
    "لاجب_سيرفير_ساف_توكينس": "lagp.server.save_tokens",
    "لاجب_سيرفير_فيتش_كوديكس_موديلس": "lagp.server.fetch_codex_models",
    "لاجب_سيرفير_قائمة_وبيني_موديلس": "lagp.server.list_openai_models",
    "لاجب_سيرفير_قائمة_ولاما_موديلس": "lagp.server.list_ollama_models",
    "لاجب_سيرفير_كونفيرت_ميساجيس_إلى_كوديكس_ينبوت": "lagp.server.convert_messages_to_codex_input",
    "لاجب_سيرفير_لوجين": "lagp.server.login",
    "لاجب_سيرفير_مين": "lagp.server.main",
    "لاجب_سيرفير_هاندل_تشات_كومبليتيونس": "lagp.server.handle_chat_completions",
    "لاجب_سيرفير_هاندل_ريسبونسيس_ابي": "lagp.server.handle_responses_api",
    "لاجب_سيرفير_هاندل_ولاما_تشات": "lagp.server.handle_ollama_chat",
    "لاجب_سيرفير_يكستراكت_اكاونت_يد": "lagp.server.extract_account_id",
    "لاجب_سيرفير_يكستراكت_سيستيم_برومبت": "lagp.server.extract_system_prompt",
}

LAGP_CONSTS = {
    "لاجب_سيرفير_BOLD": "lagp.server.BOLD",
    "لاجب_سيرفير_CODEX_URL": "lagp.server.CODEX_URL",
    "لاجب_سيرفير_CODEX_كلينت_فيرسيون": "lagp.server.CODEX_CLIENT_VERSION",
    "لاجب_سيرفير_CODEX_موديلس_URL": "lagp.server.CODEX_MODELS_URL",
    "لاجب_سيرفير_CYAN": "lagp.server.CYAN",
    "لاجب_سيرفير_DIM": "lagp.server.DIM",
    "لاجب_سيرفير_GREEN": "lagp.server.GREEN",
    "لاجب_سيرفير_NO_بروسير": "lagp.server.NO_BROWSER",
    "لاجب_سيرفير_OAUTH_SCOPE": "lagp.server.OAUTH_SCOPE",
    "لاجب_سيرفير_PORT": "lagp.server.PORT",
    "لاجب_سيرفير_RED": "lagp.server.RED",
    "لاجب_سيرفير_RESET": "lagp.server.RESET",
    "لاجب_سيرفير_SYNC_TO": "lagp.server.SYNC_TO",
    "لاجب_سيرفير_SYNC_سيكريت": "lagp.server.SYNC_SECRET",
    "لاجب_سيرفير_TOKEN_URL": "lagp.server.TOKEN_URL",
    "لاجب_سيرفير_اوثوريز_URL": "lagp.server.AUTHORIZE_URL",
    "لاجب_سيرفير_رد_نداء_HOST": "lagp.server.CALLBACK_HOST",
    "لاجب_سيرفير_رد_نداء_PORT": "lagp.server.CALLBACK_PORT",
    "لاجب_سيرفير_ريديريكت_URI": "lagp.server.REDIRECT_URI",
    "لاجب_سيرفير_كلينت_ID": "lagp.server.CLIENT_ID",
    "لاجب_سيرفير_يلو": "lagp.server.YELLOW",
}

IMPORT_MODULES = ['lagp', 'lagp.server']
IMPORT_CHECK = r"(?<![\w.])(?:lagp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAGP_HELP = [
    "# lagp - مكتبة lagp للغة APL",
]

_LAGP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lagp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAGP_CONSTS:
        return LAGP_CONSTS[word]
    if word in LAGP_FUNCS:
        return LAGP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAGP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAGP_TOKEN.sub(_lagp_replace, text)
