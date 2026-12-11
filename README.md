# مكتبة spsdk_pyocd للغة APL

مكتبة spsdk_pyocd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spsdk_pyocd`.

## التثبيت

```
عمار مكتبة تحميل spsdk_pyocd
```

أو من داخل مشروعك:

```apl
استورد spsdk_pyocd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spsdk_pyocd`، فلازم تكون متسطبة:

```
pip install spsdk-pyocd
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 15، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD` | `spsdk_pyocd.probe.DebugProbePyOCD` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_أغلق` | `spsdk_pyocd.probe.DebugProbePyOCD.close` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_اسيرت_ريسيت_سطر` | `spsdk_pyocd.probe.DebugProbePyOCD.assert_reset_line` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_افتح` | `spsdk_pyocd.probe.DebugProbePyOCD.open` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_تراك_كس_اقرأ` | `spsdk_pyocd.probe.DebugProbePyOCD.trace_cs_read` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_تراك_كس_اكتب` | `spsdk_pyocd.probe.DebugProbePyOCD.trace_cs_write` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_جلب_كونيكتيد_بروبيس` | `spsdk_pyocd.probe.DebugProbePyOCD.get_connected_probes` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_ريسيت` | `spsdk_pyocd.probe.DebugProbePyOCD.reset` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_كوريسيغت_ريج_اقرأ` | `spsdk_pyocd.probe.DebugProbePyOCD.coresight_reg_read` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_كوريسيغت_ريج_اكتب` | `spsdk_pyocd.probe.DebugProbePyOCD.coresight_reg_write` | دالة |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_كونيكت` | `spsdk_pyocd.probe.DebugProbePyOCD.connect` | دالة |
| `سبسدك_بيوكد_بروتوكولس_جلب_ديبوج_بروب_بروتوكول` | `spsdk_pyocd.protocols.get_debug_probe_protocol` | دالة |
| `سبسدك_بيوكد_بروتوكولس_ديبوج_بروب_بروتوكول` | `spsdk_pyocd.protocols.DebugProbeProtocol` | دالة |
| `سبسدك_بيوكد_بروتوكولس_ديبوج_بروب_بروتوكول_فروم_لابيل` | `spsdk_pyocd.protocols.DebugProbeProtocol.from_label` | دالة |
| `سبسدك_بيوكد_بروتوكولس_ديبوج_بروب_بروتوكول_لابيلس` | `spsdk_pyocd.protocols.DebugProbeProtocol.labels` | دالة |
| `سبسدك_بيوكد_MIN_SPSDK_فيرسيون_STR` | `spsdk_pyocd.MIN_SPSDK_VERSION_STR` | ثابت |
| `سبسدك_بيوكد_بروب_TRACE_ينابل` | `spsdk_pyocd.probe.TRACE_ENABLE` | ثابت |
| `سبسدك_بيوكد_بروب_ديبوج_بروب_بي_OCD_NAME` | `spsdk_pyocd.probe.DebugProbePyOCD.NAME` | ثابت |
