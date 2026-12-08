# مكتبة lagp للغة APL

مكتبة lagp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lagp`.

## التثبيت

```
عمار مكتبة تحميل lagp
```

أو من داخل مشروعك:

```apl
استورد lagp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lagp`، فلازم تكون متسطبة:

```
pip install lagp
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 28، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لاجب_سيرفير_O_اوث_رد_نداء_هاندلير` | `lagp.server.OAuthCallbackHandler` | دالة |
| `لاجب_سيرفير_O_اوث_رد_نداء_هاندلير_دو_GET` | `lagp.server.OAuthCallbackHandler.do_GET` | دالة |
| `لاجب_سيرفير_O_اوث_رد_نداء_هاندلير_يكستشانج_كود` | `lagp.server.OAuthCallbackHandler.exchange_code` | دالة |
| `لاجب_سيرفير_اوث_رد_نداء` | `lagp.server.auth_callback` | دالة |
| `لاجب_سيرفير_بدء_رد_نداء_سيرفير` | `lagp.server.start_callback_server` | دالة |
| `لاجب_سيرفير_بروكسي_كل` | `lagp.server.proxy_all` | دالة |
| `لاجب_سيرفير_بروكسي_كوديكس_ريكويست` | `lagp.server.proxy_codex_request` | دالة |
| `لاجب_سيرفير_برينت_ستارتوب_بانير` | `lagp.server.print_startup_banner` | دالة |
| `لاجب_سيرفير_تشيك_ابي_مفتاح` | `lagp.server.check_api_key` | دالة |
| `لاجب_سيرفير_جلب_اوث_ملف` | `lagp.server.get_auth_file` | دالة |
| `لاجب_سيرفير_جلب_فاليد_توكين` | `lagp.server.get_valid_token` | دالة |
| `لاجب_سيرفير_جينيرات_بك` | `lagp.server.generate_pkce` | دالة |
| `لاجب_سيرفير_حمّل_توكينس` | `lagp.server.load_tokens` | دالة |
| `لاجب_سيرفير_ريسولف_كوديكس_موديل` | `lagp.server.resolve_codex_model` | دالة |
| `لاجب_سيرفير_ريسيف_تزامن_توكينس` | `lagp.server.receive_sync_tokens` | دالة |
| `لاجب_سيرفير_ريفريش_اكسيس_توكين` | `lagp.server.refresh_access_token` | دالة |
| `لاجب_سيرفير_ساف_توكينس` | `lagp.server.save_tokens` | دالة |
| `لاجب_سيرفير_فيتش_كوديكس_موديلس` | `lagp.server.fetch_codex_models` | دالة |
| `لاجب_سيرفير_قائمة_وبيني_موديلس` | `lagp.server.list_openai_models` | دالة |
| `لاجب_سيرفير_قائمة_ولاما_موديلس` | `lagp.server.list_ollama_models` | دالة |
| `لاجب_سيرفير_كونفيرت_ميساجيس_إلى_كوديكس_ينبوت` | `lagp.server.convert_messages_to_codex_input` | دالة |
| `لاجب_سيرفير_لوجين` | `lagp.server.login` | دالة |
| `لاجب_سيرفير_مين` | `lagp.server.main` | دالة |
| `لاجب_سيرفير_هاندل_تشات_كومبليتيونس` | `lagp.server.handle_chat_completions` | دالة |
| `لاجب_سيرفير_هاندل_ريسبونسيس_ابي` | `lagp.server.handle_responses_api` | دالة |
| `لاجب_سيرفير_هاندل_ولاما_تشات` | `lagp.server.handle_ollama_chat` | دالة |
| `لاجب_سيرفير_يكستراكت_اكاونت_يد` | `lagp.server.extract_account_id` | دالة |
| `لاجب_سيرفير_يكستراكت_سيستيم_برومبت` | `lagp.server.extract_system_prompt` | دالة |
| `لاجب_سيرفير_BOLD` | `lagp.server.BOLD` | ثابت |
| `لاجب_سيرفير_CODEX_URL` | `lagp.server.CODEX_URL` | ثابت |
| `لاجب_سيرفير_CODEX_كلينت_فيرسيون` | `lagp.server.CODEX_CLIENT_VERSION` | ثابت |
| `لاجب_سيرفير_CODEX_موديلس_URL` | `lagp.server.CODEX_MODELS_URL` | ثابت |
| `لاجب_سيرفير_CYAN` | `lagp.server.CYAN` | ثابت |
| `لاجب_سيرفير_DIM` | `lagp.server.DIM` | ثابت |
| `لاجب_سيرفير_GREEN` | `lagp.server.GREEN` | ثابت |
| `لاجب_سيرفير_NO_بروسير` | `lagp.server.NO_BROWSER` | ثابت |
| `لاجب_سيرفير_OAUTH_SCOPE` | `lagp.server.OAUTH_SCOPE` | ثابت |
| `لاجب_سيرفير_PORT` | `lagp.server.PORT` | ثابت |
| `لاجب_سيرفير_RED` | `lagp.server.RED` | ثابت |
| `لاجب_سيرفير_RESET` | `lagp.server.RESET` | ثابت |
| `لاجب_سيرفير_SYNC_TO` | `lagp.server.SYNC_TO` | ثابت |
| `لاجب_سيرفير_SYNC_سيكريت` | `lagp.server.SYNC_SECRET` | ثابت |
| `لاجب_سيرفير_TOKEN_URL` | `lagp.server.TOKEN_URL` | ثابت |
| `لاجب_سيرفير_اوثوريز_URL` | `lagp.server.AUTHORIZE_URL` | ثابت |
| `لاجب_سيرفير_رد_نداء_HOST` | `lagp.server.CALLBACK_HOST` | ثابت |
| `لاجب_سيرفير_رد_نداء_PORT` | `lagp.server.CALLBACK_PORT` | ثابت |
| `لاجب_سيرفير_ريديريكت_URI` | `lagp.server.REDIRECT_URI` | ثابت |
| `لاجب_سيرفير_كلينت_ID` | `lagp.server.CLIENT_ID` | ثابت |
| `لاجب_سيرفير_يلو` | `lagp.server.YELLOW` | ثابت |
