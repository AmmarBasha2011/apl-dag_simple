"""مولّد تلقائياً — مكتبة dag_simple لـ APL.

مكتبة dag_simple للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dag_simple، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAG_SIMPLE_FUNCS = {
    "داج_سيمبل_داج_DAG": "dag_simple.dag.DAG",
    "داج_سيمبل_داج_DAG_أضف_نود": "dag_simple.dag.DAG.add_node",
    "داج_سيمبل_داج_DAG_أضف_نوديس": "dag_simple.dag.DAG.add_nodes",
    "داج_سيمبل_داج_DAG_جلب_نود": "dag_simple.dag.DAG.get_node",
    "داج_سيمبل_داج_DAG_جلب_يكسيكوتيون_وردير": "dag_simple.dag.DAG.get_execution_order",
    "داج_سيمبل_داج_DAG_فيسواليز_كل": "dag_simple.dag.DAG.visualize_all",
    "داج_سيمبل_داج_DAG_يكسيكوت": "dag_simple.dag.DAG.execute",
    "داج_سيمبل_داج_DAG_يكسيكوت_اسينك": "dag_simple.dag.DAG.execute_async",
    "داج_سيمبل_داج_DAG_يكسيكوت_كل": "dag_simple.dag.DAG.execute_all",
    "داج_سيمبل_داج_DAG_يكسيكوت_كل_اسينك": "dag_simple.dag.DAG.execute_all_async",
    "داج_سيمبل_فاليداتيون_فاليدات_اوتبوت_نوع": "dag_simple.validation.validate_output_type",
    "داج_سيمبل_فاليداتيون_فاليدات_نو_سيكليس": "dag_simple.validation.validate_no_cycles",
    "داج_سيمبل_فاليداتيون_فاليدات_ينبوت_أنواع": "dag_simple.validation.validate_input_types",
    "داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست": "dag_simple.context.ExecutionContext",
    "داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_أضف_إلى_مسار": "dag_simple.context.ExecutionContext.add_to_path",
    "داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_جلب_ذاكرة_مؤقتة_قفل": "dag_simple.context.ExecutionContext.get_cache_lock",
    "داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_جلب_مخزّن": "dag_simple.context.ExecutionContext.get_cached",
    "داج_سيمبل_كونتيكست_يكسيكوتيون_كونتيكست_ضبط_مخزّن": "dag_simple.context.ExecutionContext.set_cached",
    "داج_سيمبل_يكسيبتيونس_DAG_خطأ": "dag_simple.exceptions.DAGError",
    "داج_سيمبل_يكسيبتيونس_دورة_ديتيكتيد_خطأ": "dag_simple.exceptions.CycleDetectedError",
    "داج_سيمبل_يكسيبتيونس_فاليداتيون_خطأ": "dag_simple.exceptions.ValidationError",
    "داج_سيمبل_يكسيبتيونس_ميسينج_ديبيندينسي_خطأ": "dag_simple.exceptions.MissingDependencyError",
    "داج_سيمبل_يكسيبتيونس_نود_يكسيكوتيون_خطأ": "dag_simple.exceptions.NodeExecutionError",
    "داج_سيمبل_يكسيكوتيون_شغّل_اسينك": "dag_simple.execution.run_async",
    "داج_سيمبل_يكسيكوتيون_شغّل_اسينك_ين_بروسيس": "dag_simple.execution.run_async_in_process",
    "داج_سيمبل_يكسيكوتيون_شغّل_تزامن": "dag_simple.execution.run_sync",
    "داج_سيمبل_يكسيكوتيون_شغّل_تزامن_ين_بروسيس": "dag_simple.execution.run_sync_in_process",
    "داج_سيمبل_يكسيكوتيون_يملك_اسينك_نوديس": "dag_simple.execution.has_async_nodes",
    "داج_سيمبل_ينتروسبيكتيون_إلى_ميرميد": "dag_simple.introspection.to_mermaid",
    "داج_سيمبل_ينتروسبيكتيون_توبولوجيكال_رتّب": "dag_simple.introspection.topological_sort",
    "داج_سيمبل_ينتروسبيكتيون_جراف_قاموس": "dag_simple.introspection.graph_dict",
    "داج_سيمبل_ينتروسبيكتيون_جلب_كل_ديبيندينسيس": "dag_simple.introspection.get_all_dependencies",
    "داج_سيمبل_ينتروسبيكتيون_فيسواليز": "dag_simple.introspection.visualize",
}

DAG_SIMPLE_CONSTS = {
    "داج_سيمبل_داج_TYPE_تشيكينج": "dag_simple.dag.TYPE_CHECKING",
    "داج_سيمبل_فاليداتيون_TYPE_تشيكينج": "dag_simple.validation.TYPE_CHECKING",
    "داج_سيمبل_يكسيكوتيون_TYPE_تشيكينج": "dag_simple.execution.TYPE_CHECKING",
    "داج_سيمبل_ينتروسبيكتيون_TYPE_تشيكينج": "dag_simple.introspection.TYPE_CHECKING",
}

IMPORT_MODULES = ['dag_simple', 'dag_simple.context', 'dag_simple.dag', 'dag_simple.exceptions', 'dag_simple.execution', 'dag_simple.introspection', 'dag_simple.node', 'dag_simple.validation']
IMPORT_CHECK = r"(?<![\w.])(?:dag_simple)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAG_SIMPLE_HELP = [
    "# dag_simple - مكتبة dag_simple للغة APL",
]

_DAG_SIMPLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dag_simple_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAG_SIMPLE_CONSTS:
        return DAG_SIMPLE_CONSTS[word]
    if word in DAG_SIMPLE_FUNCS:
        return DAG_SIMPLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAG_SIMPLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAG_SIMPLE_TOKEN.sub(_dag_simple_replace, text)
