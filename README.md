Last updated: 2026-12-08

# مكتبة rtm_mcp للغة APL

مكتبة rtm_mcp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rtm_mcp`.

## التثبيت

```
عمار مكتبة تحميل rtm_mcp
```

أو من داخل مشروعك:

```apl
استورد rtm_mcp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rtm_mcp`، فلازم تكون متسطبة:

```
pip install rtm-mcp
```

## الكلمات اللي بتضيفها

**53 عنصراً عربياً** (الدوال: 50، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رتم_مكب_أنواع_RTM_تاج` | `rtm_mcp.types.RTMTag` | دالة |
| `رتم_مكب_أنواع_RTM_تاسك` | `rtm_mcp.types.RTMTask` | دالة |
| `رتم_مكب_أنواع_RTM_جمّع` | `rtm_mcp.types.RTMGroup` | دالة |
| `رتم_مكب_أنواع_RTM_ريسبونس` | `rtm_mcp.types.RTMResponse` | دالة |
| `رتم_مكب_أنواع_RTM_سيتينجس` | `rtm_mcp.types.RTMSettings` | دالة |
| `رتم_مكب_أنواع_RTM_قائمة` | `rtm_mcp.types.RTMList` | دالة |
| `رتم_مكب_أنواع_RTM_كونتاكت` | `rtm_mcp.types.RTMContact` | دالة |
| `رتم_مكب_أنواع_RTM_لوكاتيون` | `rtm_mcp.types.RTMLocation` | دالة |
| `رتم_مكب_أنواع_RTM_نوت` | `rtm_mcp.types.RTMNote` | دالة |
| `رتم_مكب_أنواع_تاسك_يدينتيفير` | `rtm_mcp.types.TaskIdentifier` | دالة |
| `رتم_مكب_أنواع_ريسبونس_ميتاداتا` | `rtm_mcp.types.ResponseMetadata` | دالة |
| `رتم_مكب_إعداد_RTM_إعداد` | `rtm_mcp.config.RTMConfig` | دالة |
| `رتم_مكب_إعداد_RTM_إعداد_حمّل` | `rtm_mcp.config.RTMConfig.load` | دالة |
| `رتم_مكب_إعداد_RTM_إعداد_ساف` | `rtm_mcp.config.RTMConfig.save` | دالة |
| `رتم_مكب_إعداد_RTM_إعداد_هل_كونفيجوريد` | `rtm_mcp.config.RTMConfig.is_configured` | دالة |
| `رتم_مكب_تولس_تاسكس_ريجيستير_تاسك_تولس` | `rtm_mcp.tools.tasks.register_task_tools` | دالة |
| `رتم_مكب_تولس_ليستس_ريجيستير_قائمة_تولس` | `rtm_mcp.tools.lists.register_list_tools` | دالة |
| `رتم_مكب_تولس_نوتيس_ريجيستير_نوت_تولس` | `rtm_mcp.tools.notes.register_note_tools` | دالة |
| `رتم_مكب_تولس_وتيليتيس_ريجيستير_وتيليتي_تولس` | `rtm_mcp.tools.utilities.register_utility_tools` | دالة |
| `رتم_مكب_ريسبونس_بويلدير_بارس_تاسكس_ريسبونس` | `rtm_mcp.response_builder.parse_tasks_response` | دالة |
| `رتم_مكب_ريسبونس_بويلدير_بارس_ليستس_ريسبونس` | `rtm_mcp.response_builder.parse_lists_response` | دالة |
| `رتم_مكب_ريسبونس_بويلدير_بريوريتي_إلى_كود` | `rtm_mcp.response_builder.priority_to_code` | دالة |
| `رتم_مكب_ريسبونس_بويلدير_بويلد_ريسبونس` | `rtm_mcp.response_builder.build_response` | دالة |
| `رتم_مكب_ريسبونس_بويلدير_جلب_ترانساكتيون_يد` | `rtm_mcp.response_builder.get_transaction_id` | دالة |
| `رتم_مكب_ريسبونس_بويلدير_فورمات_تاسك` | `rtm_mcp.response_builder.format_task` | دالة |
| `رتم_مكب_ريسبونس_بويلدير_فورمات_قائمة` | `rtm_mcp.response_builder.format_list` | دالة |
| `رتم_مكب_سكريبتس_سيتوب_اوث_برينت_ستيب` | `rtm_mcp.scripts.setup_auth.print_step` | دالة |
| `رتم_مكب_سكريبتس_سيتوب_اوث_برينت_هيدير` | `rtm_mcp.scripts.setup_auth.print_header` | دالة |
| `رتم_مكب_سكريبتس_سيتوب_اوث_شغّل_سيتوب` | `rtm_mcp.scripts.setup_auth.run_setup` | دالة |
| `رتم_مكب_سكريبتس_سيتوب_اوث_مين` | `rtm_mcp.scripts.setup_auth.main` | دالة |
| `رتم_مكب_سيرفير_جلب_كلينت` | `rtm_mcp.server.get_client` | دالة |
| `رتم_مكب_سيرفير_ليفيسبان` | `rtm_mcp.server.lifespan` | دالة |
| `رتم_مكب_سيرفير_مين` | `rtm_mcp.server.main` | دالة |
| `رتم_مكب_كلينت_RTM_اوث_فلو` | `rtm_mcp.client.RTMAuthFlow` | دالة |
| `رتم_مكب_كلينت_RTM_اوث_فلو_جلب_اوث_ورل` | `rtm_mcp.client.RTMAuthFlow.get_auth_url` | دالة |
| `رتم_مكب_كلينت_RTM_اوث_فلو_جلب_توكين` | `rtm_mcp.client.RTMAuthFlow.get_token` | دالة |
| `رتم_مكب_كلينت_RTM_اوث_فلو_جلب_فروب` | `rtm_mcp.client.RTMAuthFlow.get_frob` | دالة |
| `رتم_مكب_كلينت_RTM_كلينت` | `rtm_mcp.client.RTMClient` | دالة |
| `رتم_مكب_كلينت_RTM_كلينت_أغلق` | `rtm_mcp.client.RTMClient.close` | دالة |
| `رتم_مكب_كلينت_RTM_كلينت_استدعاء` | `rtm_mcp.client.RTMClient.call` | دالة |
| `رتم_مكب_كلينت_RTM_كلينت_تشيك_توكين` | `rtm_mcp.client.RTMClient.check_token` | دالة |
| `رتم_مكب_كلينت_RTM_كلينت_تيست_يتشو` | `rtm_mcp.client.RTMClient.test_echo` | دالة |
| `رتم_مكب_كلينت_RTM_كلينت_جلب_تيميلين` | `rtm_mcp.client.RTMClient.get_timeline` | دالة |
| `رتم_مكب_يكسيبتيونس_RTM_اوث_خطأ` | `rtm_mcp.exceptions.RTMAuthError` | دالة |
| `رتم_مكب_يكسيبتيونس_RTM_خطأ` | `rtm_mcp.exceptions.RTMError` | دالة |
| `رتم_مكب_يكسيبتيونس_RTM_فاليداتيون_خطأ` | `rtm_mcp.exceptions.RTMValidationError` | دالة |
| `رتم_مكب_يكسيبتيونس_RTM_معدل_حد_خطأ` | `rtm_mcp.exceptions.RTMRateLimitError` | دالة |
| `رتم_مكب_يكسيبتيونس_RTM_نوت_فاوند_خطأ` | `rtm_mcp.exceptions.RTMNotFoundError` | دالة |
| `رتم_مكب_يكسيبتيونس_RTM_نيتورك_خطأ` | `rtm_mcp.exceptions.RTMNetworkError` | دالة |
| `رتم_مكب_يكسيبتيونس_ريس_فور_خطأ` | `rtm_mcp.exceptions.raise_for_error` | دالة |
| `رتم_مكب_إعداد_RTM_API_URL` | `rtm_mcp.config.RTM_API_URL` | ثابت |
| `رتم_مكب_إعداد_RTM_AUTH_URL` | `rtm_mcp.config.RTM_AUTH_URL` | ثابت |
| `رتم_مكب_كلينت_RTM_API_URL` | `rtm_mcp.client.RTM_API_URL` | ثابت |
