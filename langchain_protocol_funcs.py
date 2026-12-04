"""مولّد تلقائياً — مكتبة langchain_protocol لـ APL.

مكتبة langchain_protocol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_protocol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_PROTOCOL_FUNCS = {
    "لانجتشين_بروتوكول_بروتوكول_اجينت_تري_نود": "langchain_protocol.protocol.AgentTreeNode",
    "لانجتشين_بروتوكول_بروتوكول_اجينت_جلب_تري": "langchain_protocol.protocol.AgentGetTree",
    "لانجتشين_بروتوكول_بروتوكول_اجينت_جلب_تري_بارامس": "langchain_protocol.protocol.AgentGetTreeParams",
    "لانجتشين_بروتوكول_بروتوكول_اجينت_ستاتوس_ينتري": "langchain_protocol.protocol.AgentStatusEntry",
    "لانجتشين_بروتوكول_بروتوكول_اجينت_نتيجة": "langchain_protocol.protocol.AgentResult",
    "لانجتشين_بروتوكول_بروتوكول_اوتبوت_توكين_ديتيلس": "langchain_protocol.protocol.OutputTokenDetails",
    "لانجتشين_بروتوكول_بروتوكول_اوديو_كونتينت_بلوك": "langchain_protocol.protocol.AudioContentBlock",
    "لانجتشين_بروتوكول_بروتوكول_بلوك_فرق": "langchain_protocol.protocol.BlockDelta",
    "لانجتشين_بروتوكول_بروتوكول_بلوك_فرق_فيلدس": "langchain_protocol.protocol.BlockDeltaFields",
    "لانجتشين_بروتوكول_بروتوكول_بيانات_فرق": "langchain_protocol.protocol.DataDelta",
    "لانجتشين_بروتوكول_بروتوكول_تاسكس_يفينت": "langchain_protocol.protocol.TasksEvent",
    "لانجتشين_بروتوكول_بروتوكول_تشيكبوينت": "langchain_protocol.protocol.Checkpoint",
    "لانجتشين_بروتوكول_بروتوكول_تشيكبوينت_ريف": "langchain_protocol.protocol.CheckpointRef",
    "لانجتشين_بروتوكول_بروتوكول_تشيكبوينت_سوماري": "langchain_protocol.protocol.CheckpointSummary",
    "لانجتشين_بروتوكول_بروتوكول_تشيكبوينتس_يفينت": "langchain_protocol.protocol.CheckpointsEvent",
    "لانجتشين_بروتوكول_بروتوكول_تول_استدعاء": "langchain_protocol.protocol.ToolCall",
    "لانجتشين_بروتوكول_بروتوكول_تول_استدعاء_فرق": "langchain_protocol.protocol.ToolCallDelta",
    "لانجتشين_بروتوكول_بروتوكول_تول_استدعاء_مقطع": "langchain_protocol.protocol.ToolCallChunk",
    "لانجتشين_بروتوكول_بروتوكول_تول_اوتبوت_فرق_بيانات": "langchain_protocol.protocol.ToolOutputDeltaData",
    "لانجتشين_بروتوكول_بروتوكول_تول_خطأ_بيانات": "langchain_protocol.protocol.ToolErrorData",
    "لانجتشين_بروتوكول_بروتوكول_تول_ستارتيد_بيانات": "langchain_protocol.protocol.ToolStartedData",
    "لانجتشين_بروتوكول_بروتوكول_تول_فينيشيد_بيانات": "langchain_protocol.protocol.ToolFinishedData",
    "لانجتشين_بروتوكول_بروتوكول_تولس_يفينت": "langchain_protocol.protocol.ToolsEvent",
    "لانجتشين_بروتوكول_بروتوكول_حالة_جلب": "langchain_protocol.protocol.StateGet",
    "لانجتشين_بروتوكول_بروتوكول_حالة_جلب_بارامس": "langchain_protocol.protocol.StateGetParams",
    "لانجتشين_بروتوكول_بروتوكول_حالة_جلب_نتيجة": "langchain_protocol.protocol.StateGetResult",
    "لانجتشين_بروتوكول_بروتوكول_حالة_فورك": "langchain_protocol.protocol.StateFork",
    "لانجتشين_بروتوكول_بروتوكول_حالة_فورك_بارامس": "langchain_protocol.protocol.StateForkParams",
    "لانجتشين_بروتوكول_بروتوكول_حالة_فورك_نتيجة": "langchain_protocol.protocol.StateForkResult",
    "لانجتشين_بروتوكول_بروتوكول_حالة_قائمة_تشيكبوينتس": "langchain_protocol.protocol.StateListCheckpoints",
    "لانجتشين_بروتوكول_بروتوكول_خطأ_ريسبونس": "langchain_protocol.protocol.ErrorResponse",
    "لانجتشين_بروتوكول_بروتوكول_ريسبونس_ميتا": "langchain_protocol.protocol.ResponseMeta",
    "لانجتشين_بروتوكول_بروتوكول_ريسونينج_فرق": "langchain_protocol.protocol.ReasoningDelta",
    "لانجتشين_بروتوكول_بروتوكول_ريسونينج_كونتينت_بلوك": "langchain_protocol.protocol.ReasoningContentBlock",
    "لانجتشين_بروتوكول_بروتوكول_ريكونيكت_بارامس": "langchain_protocol.protocol.ReconnectParams",
    "لانجتشين_بروتوكول_بروتوكول_ريكونيكت_نتيجة": "langchain_protocol.protocol.ReconnectResult",
    "لانجتشين_بروتوكول_بروتوكول_سوبسكريب_بارامس": "langchain_protocol.protocol.SubscribeParams",
    "لانجتشين_بروتوكول_بروتوكول_سوبسكريب_نتيجة": "langchain_protocol.protocol.SubscribeResult",
    "لانجتشين_بروتوكول_بروتوكول_سوبسكريبتيون_ريكونيكت": "langchain_protocol.protocol.SubscriptionReconnect",
    "لانجتشين_بروتوكول_بروتوكول_سوبسكريبتيون_سوبسكريب": "langchain_protocol.protocol.SubscriptionSubscribe",
    "لانجتشين_بروتوكول_بروتوكول_سوبسكريبتيون_ونسوبسكريب": "langchain_protocol.protocol.SubscriptionUnsubscribe",
    "لانجتشين_بروتوكول_بروتوكول_سيتاتيون": "langchain_protocol.protocol.Citation",
    "لانجتشين_بروتوكول_بروتوكول_سيرفير_تول_استدعاء": "langchain_protocol.protocol.ServerToolCall",
    "لانجتشين_بروتوكول_بروتوكول_سيرفير_تول_استدعاء_مقطع": "langchain_protocol.protocol.ServerToolCallChunk",
    "لانجتشين_بروتوكول_بروتوكول_سيرفير_تول_نتيجة": "langchain_protocol.protocol.ServerToolResult",
    "لانجتشين_بروتوكول_بروتوكول_شغّل_بدء": "langchain_protocol.protocol.RunStart",
    "لانجتشين_بروتوكول_بروتوكول_شغّل_بدء_بارامس": "langchain_protocol.protocol.RunStartParams",
    "لانجتشين_بروتوكول_بروتوكول_شغّل_سيند": "langchain_protocol.protocol.RunSend",
    "لانجتشين_بروتوكول_بروتوكول_شغّل_نتيجة": "langchain_protocol.protocol.RunResult",
    "لانجتشين_بروتوكول_بروتوكول_فيديو_كونتينت_بلوك": "langchain_protocol.protocol.VideoContentBlock",
    "لانجتشين_بروتوكول_بروتوكول_قائمة_تشيكبوينتس_بارامس": "langchain_protocol.protocol.ListCheckpointsParams",
    "لانجتشين_بروتوكول_بروتوكول_قائمة_تشيكبوينتس_نتيجة": "langchain_protocol.protocol.ListCheckpointsResult",
    "لانجتشين_بروتوكول_بروتوكول_قيم_يفينت": "langchain_protocol.protocol.ValuesEvent",
    "لانجتشين_بروتوكول_بروتوكول_كوستوم_بيانات": "langchain_protocol.protocol.CustomData",
    "لانجتشين_بروتوكول_بروتوكول_كوستوم_يفينت": "langchain_protocol.protocol.CustomEvent",
    "لانجتشين_بروتوكول_بروتوكول_كوماند_ريسبونس": "langchain_protocol.protocol.CommandResponse",
    "لانجتشين_بروتوكول_بروتوكول_كونتينت_بلوك_بدء_بيانات": "langchain_protocol.protocol.ContentBlockStartData",
    "لانجتشين_بروتوكول_بروتوكول_كونتينت_بلوك_فرق_بيانات": "langchain_protocol.protocol.ContentBlockDeltaData",
    "لانجتشين_بروتوكول_بروتوكول_كونتينت_بلوك_فينيش_بيانات": "langchain_protocol.protocol.ContentBlockFinishData",
    "لانجتشين_بروتوكول_بروتوكول_لانج_سميث_تراسير": "langchain_protocol.protocol.LangSmithTracer",
    "لانجتشين_بروتوكول_بروتوكول_ليفيسيكل_بيانات": "langchain_protocol.protocol.LifecycleData",
    "لانجتشين_بروتوكول_بروتوكول_ليفيسيكل_كاوس_تول_استدعاء": "langchain_protocol.protocol.LifecycleCauseToolCall",
    "لانجتشين_بروتوكول_بروتوكول_ليفيسيكل_كاوس_سيند": "langchain_protocol.protocol.LifecycleCauseSend",
    "لانجتشين_بروتوكول_بروتوكول_ليفيسيكل_كاوس_يدج": "langchain_protocol.protocol.LifecycleCauseEdge",
    "لانجتشين_بروتوكول_بروتوكول_ليفيسيكل_يفينت": "langchain_protocol.protocol.LifecycleEvent",
    "لانجتشين_بروتوكول_بروتوكول_ملف_كونتينت_بلوك": "langchain_protocol.protocol.FileContentBlock",
    "لانجتشين_بروتوكول_بروتوكول_ميساج_بدء_بيانات": "langchain_protocol.protocol.MessageStartData",
    "لانجتشين_بروتوكول_بروتوكول_ميساج_خطأ_بيانات": "langchain_protocol.protocol.MessageErrorData",
    "لانجتشين_بروتوكول_بروتوكول_ميساج_فينيش_بيانات": "langchain_protocol.protocol.MessageFinishData",
    "لانجتشين_بروتوكول_بروتوكول_ميساج_ميتاداتا": "langchain_protocol.protocol.MessageMetadata",
    "لانجتشين_بروتوكول_بروتوكول_ميساجيس_يفينت": "langchain_protocol.protocol.MessagesEvent",
    "لانجتشين_بروتوكول_بروتوكول_نص_فرق": "langchain_protocol.protocol.TextDelta",
    "لانجتشين_بروتوكول_بروتوكول_نص_كونتينت_بلوك": "langchain_protocol.protocol.TextContentBlock",
    "لانجتشين_بروتوكول_بروتوكول_نون_ستاندارد_انوتاتيون": "langchain_protocol.protocol.NonStandardAnnotation",
    "لانجتشين_بروتوكول_بروتوكول_نون_ستاندارد_كونتينت_بلوك": "langchain_protocol.protocol.NonStandardContentBlock",
    "لانجتشين_بروتوكول_بروتوكول_وبداتيس_بيانات": "langchain_protocol.protocol.UpdatesData",
    "لانجتشين_بروتوكول_بروتوكول_وبداتيس_يفينت": "langchain_protocol.protocol.UpdatesEvent",
    "لانجتشين_بروتوكول_بروتوكول_وساج_معلومات": "langchain_protocol.protocol.UsageInfo",
    "لانجتشين_بروتوكول_بروتوكول_ونسوبسكريب_بارامس": "langchain_protocol.protocol.UnsubscribeParams",
    "لانجتشين_بروتوكول_بروتوكول_يفينت_تدفق_ريكويست": "langchain_protocol.protocol.EventStreamRequest",
    "لانجتشين_بروتوكول_بروتوكول_يماج_كونتينت_بلوك": "langchain_protocol.protocol.ImageContentBlock",
    "لانجتشين_بروتوكول_بروتوكول_يمبتي_نتيجة": "langchain_protocol.protocol.EmptyResult",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_انسويريد_بيانات": "langchain_protocol.protocol.InputAnsweredData",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_انسويريد_يفينت": "langchain_protocol.protocol.InputAnsweredEvent",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_توكين_ديتيلس": "langchain_protocol.protocol.InputTokenDetails",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ريسبوند": "langchain_protocol.protocol.InputRespond",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ريسبوند_كثير": "langchain_protocol.protocol.InputRespondMany",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ريسبوند_واحد": "langchain_protocol.protocol.InputRespondOne",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ريسبوند_ينتري": "langchain_protocol.protocol.InputRespondEntry",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ريكويستيد_بيانات": "langchain_protocol.protocol.InputRequestedData",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ميساج": "langchain_protocol.protocol.InputMessage",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_يفينت": "langchain_protocol.protocol.InputEvent",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ينجيكت": "langchain_protocol.protocol.InputInject",
    "لانجتشين_بروتوكول_بروتوكول_ينبوت_ينجيكت_بارامس": "langchain_protocol.protocol.InputInjectParams",
    "لانجتشين_بروتوكول_بروتوكول_ينفاليد_تول_استدعاء": "langchain_protocol.protocol.InvalidToolCall",
}

LANGCHAIN_PROTOCOL_CONSTS = {
}

IMPORT_MODULES = ['langchain_protocol', 'langchain_protocol.protocol']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_protocol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_PROTOCOL_HELP = [
    "# langchain_protocol - مكتبة langchain_protocol للغة APL",
]

_LANGCHAIN_PROTOCOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_protocol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_PROTOCOL_CONSTS:
        return LANGCHAIN_PROTOCOL_CONSTS[word]
    if word in LANGCHAIN_PROTOCOL_FUNCS:
        return LANGCHAIN_PROTOCOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_PROTOCOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_PROTOCOL_TOKEN.sub(_langchain_protocol_replace, text)
