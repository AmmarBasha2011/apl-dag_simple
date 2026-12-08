# مكتبة dag_simple للغة APL

مكتبة dag_simple للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dag_simple`.

## التثبيت

```
عمار مكتبة تحميل dag_simple
```

أو من داخل مشروعك:

```apl
استورد dag_simple
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dag_simple`، فلازم تكون متسطبة:

```
pip install dag-simple
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 33، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داج_سيمبل_داج_DAG` | `dag_simple.dag.DAG` | دالة |
| `داج_سيمبل_داج_DAG_أضف_نود` | `dag_simple.dag.DAG.add_node` | دالة |
| `داج_سيمبل_داج_DAG_أضف_نوديس` | `dag_simple.dag.DAG.add_nodes` | دالة |
| `داج_سيمبل_داج_DAG_جلب_نود` | `dag_simple.dag.DAG.get_node` | دالة |
| `داج_سيمبل_داج_DAG_جلب_يكسيكوتيون_وردير` | `dag_simple.dag.DAG.get_execution_order` | دالة |
| `داج_سيمبل_داج_DAG_فيسواليز_كل` | `dag_simple.dag.DAG.visualize_all` | دالة |
| `داج_سيمبل_داج_DAG_يكسيكوت` | `dag_simple.dag.DAG.execute` | دالة |
| `داج_سيمبل_داج_DAG_يكسيكوت_اسينك` | `dag_simple.dag.DAG.execute_async` | دالة |
| `داج_سيمبل_داج_DAG_يكسيكوت_كل` | `dag_simple.dag.DAG.execute_all` | دالة |
| `داج_سيمبل_داج_DAG_يكسيكوت_كل_اسينك` | `dag_simple.dag.DAG.execute_all_async` | دالة |
| `داج_سيمبل_فاليداتيون_فاليدات_اوتبوت_نوع` | `dag_simple.validation.validate_output_type` | دالة |
| `داج_سيمبل_فاليداتيون_فاليدات_نو_سيكليس` | `dag_simple.validation.validate_no_cycles` | دالة |
| `داج_سيمبل_فاليداتيون_فاليدات_ينبوت_أنواع` | `dag_simple.validation.validate_input_types` | دالة |
| `داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست` | `dag_simple.context.ExecutionContext` | دالة |
| `داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_أضف_إلى_مسار` | `dag_simple.context.ExecutionContext.add_to_path` | دالة |
| `داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_جلب_ذاكرة_مؤقتة_قفل` | `dag_simple.context.ExecutionContext.get_cache_lock` | دالة |
| `داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_جلب_مخزّن` | `dag_simple.context.ExecutionContext.get_cached` | دالة |
| `داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_ضبط_مخزّن` | `dag_simple.context.ExecutionContext.set_cached` | دالة |
| `داج_سيمبل_يكسيبتيونس_DAG_خطأ` | `dag_simple.exceptions.DAGError` | دالة |
| `داج_سيمبل_يكسيبتيونس_دورة_ديتيكتيد_خطأ` | `dag_simple.exceptions.CycleDetectedError` | دالة |
| `داج_سيمبل_يكسيبتيونس_فاليداتيون_خطأ` | `dag_simple.exceptions.ValidationError` | دالة |
| `داج_سيمبل_يكسيبتيونس_ميسينج_ديبيندينسي_خطأ` | `dag_simple.exceptions.MissingDependencyError` | دالة |
| `داج_سيمبل_يكسيبتيونس_نود_يكسيكوتيون_خطأ` | `dag_simple.exceptions.NodeExecutionError` | دالة |
| `داج_سيمبل_يكسيكوتيون_شغّل_اسينك` | `dag_simple.execution.run_async` | دالة |
| `داج_سيمبل_يكسيكوتيون_شغّل_اسينك_ين_بروسيس` | `dag_simple.execution.run_async_in_process` | دالة |
| `داج_سيمبل_يكسيكوتيون_شغّل_تزامن` | `dag_simple.execution.run_sync` | دالة |
| `داج_سيمبل_يكسيكوتيون_شغّل_تزامن_ين_بروسيس` | `dag_simple.execution.run_sync_in_process` | دالة |
| `داج_سيمبل_يكسيكوتيون_يملك_اسينك_نوديس` | `dag_simple.execution.has_async_nodes` | دالة |
| `داج_سيمبل_ينتروسبيكتيون_إلى_ميرميد` | `dag_simple.introspection.to_mermaid` | دالة |
| `داج_سيمبل_ينتروسبيكتيون_توبولوجيكال_رتّب` | `dag_simple.introspection.topological_sort` | دالة |
| `داج_سيمبل_ينتروسبيكتيون_جراف_قاموس` | `dag_simple.introspection.graph_dict` | دالة |
| `داج_سيمبل_ينتروسبيكتيون_جلب_كل_ديبيندينسيس` | `dag_simple.introspection.get_all_dependencies` | دالة |
| `داج_سيمبل_ينتروسبيكتيون_فيسواليز` | `dag_simple.introspection.visualize` | دالة |
| `داج_سيمبل_داج_TYPE_تشيكينج` | `dag_simple.dag.TYPE_CHECKING` | ثابت |
| `داج_سيمبل_فاليداتيون_TYPE_تشيكينج` | `dag_simple.validation.TYPE_CHECKING` | ثابت |
| `داج_سيمبل_يكسيكوتيون_TYPE_تشيكينج` | `dag_simple.execution.TYPE_CHECKING` | ثابت |
| `داج_سيمبل_ينتروسبيكتيون_TYPE_تشيكينج` | `dag_simple.introspection.TYPE_CHECKING` | ثابت |
