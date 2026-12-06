"""مولّد تلقائياً — مكتبة pyfastner لـ APL.

مكتبة PyFastNER للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية PyFastNER، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFASTNER_FUNCS = {
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_بروسيس_ريبليكاتيون_كومون": "PyFastNER.ReplicationFunctionsLambda.processReplicationCommon",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_C": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_C",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_ا": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_a",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_ب": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_p",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_د": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_d",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_س": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_s",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_ك": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_c",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_ن": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_n",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_و": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_u",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_بروسيس_ريبليكاتيون_و_2": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.processReplication_w",
    "بي_فاست_NER_ريبليكاتيون_فونكتيونس_لامبدا_ريبليكاتيون_فونكتيونس_ينيت_ريبليكاتيون_فونكتيونس": "PyFastNER.ReplicationFunctionsLambda.ReplicationFunctions.initReplicationFunctions",
    "بي_فاست_NER_فاست_NER_فاست_NER": "PyFastNER.FastNER.FastNER",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس": "PyFastNER.WildCardFunctions.WildCardFunctions",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_C": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_C",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_أغلق_باران": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_closeParan",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_ا": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_a",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_افتح_باران": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_openParan",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_ب": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_b",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_ب_2": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_p",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_باك_سلاش": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_backSlash",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_د": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_d",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_زائد": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_plus",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_س": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_s",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_ك": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_c",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_ن": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_n",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_و": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_u",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_و_2": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_w",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_بروسيس_ويلد_كارد_ي": "PyFastNER.WildCardFunctions.WildCardFunctions.processWildCard_e",
    "بي_فاست_NER_ويلد_كارد_فونكتيونس_ويلد_كارد_فونكتيونس_ينيت_ويلد_كارد_فونكس": "PyFastNER.WildCardFunctions.WildCardFunctions.initWildCardFuncs",
}

PYFASTNER_CONSTS = {
}

IMPORT_MODULES = ['PyFastNER', 'PyFastNER.FastCNER', 'PyFastNER.FastNER', 'PyFastNER.IOUtils', 'PyFastNER.ReplicationFunctionsLambda', 'PyFastNER.WildCardFunctions']
IMPORT_CHECK = r"(?<![\w.])(?:PyFastNER)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFASTNER_HELP = [
    "# pyfastner - مكتبة PyFastNER للغة APL",
]

_PYFASTNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfastner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFASTNER_CONSTS:
        return PYFASTNER_CONSTS[word]
    if word in PYFASTNER_FUNCS:
        return PYFASTNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFASTNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFASTNER_TOKEN.sub(_pyfastner_replace, text)
