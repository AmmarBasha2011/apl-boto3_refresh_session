"""مولّد تلقائياً — مكتبة boto3_refresh_session لـ APL.

مكتبة boto3_refresh_session للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boto3_refresh_session، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOTO3_REFRESH_SESSION_FUNCS = {
    "بوتو٣_ريفريش_سيشن_سيسيون_ريفريشابل_سيسيون": "boto3_refresh_session.session.RefreshableSession",
    "بوتو٣_ريفريش_سيشن_سيسيون_ريفريشابل_سيسيون_جلب_افيلابل_ميثودس": "boto3_refresh_session.session.RefreshableSession.get_available_methods",
    "بوتو٣_ريفريش_سيشن_ميثودس_ستس_STS_ريفريشابل_سيسيون": "boto3_refresh_session.methods.sts.STSRefreshableSession",
    "بوتو٣_ريفريش_سيشن_ميثودس_ستس_STS_ريفريشابل_سيسيون_جلب_يدينتيتي": "boto3_refresh_session.methods.sts.STSRefreshableSession.get_identity",
    "بوتو٣_ريفريش_سيشن_ميثودس_كوستوم_كوستوم_ريفريشابل_سيسيون": "boto3_refresh_session.methods.custom.CustomRefreshableSession",
    "بوتو٣_ريفريش_سيشن_ميثودس_كوستوم_كوستوم_ريفريشابل_سيسيون_جلب_يدينتيتي": "boto3_refresh_session.methods.custom.CustomRefreshableSession.get_identity",
    "بوتو٣_ريفريش_سيشن_وتيلس_إعداد_STS_كلينت_إعداد": "boto3_refresh_session.utils.config.STSClientConfig",
    "بوتو٣_ريفريش_سيشن_وتيلس_إعداد_أساس_إعداد": "boto3_refresh_session.utils.config.BaseConfig",
    "بوتو٣_ريفريش_سيشن_وتيلس_إعداد_أساس_إعداد_حدّث": "boto3_refresh_session.utils.config.BaseConfig.update",
    "بوتو٣_ريفريش_سيشن_وتيلس_إعداد_أساس_إعداد_ضبط_افتراضي": "boto3_refresh_session.utils.config.BaseConfig.setdefault",
    "بوتو٣_ريفريش_سيشن_وتيلس_إعداد_اسوم_رول_إعداد": "boto3_refresh_session.utils.config.AssumeRoleConfig",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_STS_كلينت_بارامس": "boto3_refresh_session.utils.typing.STSClientParams",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_اسوم_رول_بارامس": "boto3_refresh_session.utils.typing.AssumeRoleParams",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_بروفيديد_كونتيكست": "boto3_refresh_session.utils.typing.ProvidedContext",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_بوليسي_ديسكريبتور_نوع": "boto3_refresh_session.utils.typing.PolicyDescriptorType",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_تاج": "boto3_refresh_session.utils.typing.Tag",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_تيمبوراري_كريدينتيالس": "boto3_refresh_session.utils.typing.TemporaryCredentials",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_يدينتيتي": "boto3_refresh_session.utils.typing.Identity",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_BRS_سيسيون": "boto3_refresh_session.utils.internal.BRSSession",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_BRS_سيسيون_ريفريشابل_كريدينتيالس": "boto3_refresh_session.utils.internal.BRSSession.refreshable_credentials",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_BRS_سيسيون_وهومي": "boto3_refresh_session.utils.internal.BRSSession.whoami",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_ريجيستري": "boto3_refresh_session.utils.internal.Registry",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_ريفريشابل_سيسيون": "boto3_refresh_session.utils.internal.refreshable_session",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_كريدينتيال_بروفيدير": "boto3_refresh_session.utils.internal.CredentialProvider",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_كريدينتيال_بروفيدير_جلب_يدينتيتي": "boto3_refresh_session.utils.internal.CredentialProvider.get_identity",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_خطأ": "boto3_refresh_session.exceptions.BRSError",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_ريكويست_خطأ": "boto3_refresh_session.exceptions.BRSRequestError",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_فاليداتيون_خطأ": "boto3_refresh_session.exceptions.BRSValidationError",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_كريدينتيال_خطأ": "boto3_refresh_session.exceptions.BRSCredentialError",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_كونفيجوراتيون_خطأ": "boto3_refresh_session.exceptions.BRSConfigurationError",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_كونيكتيون_خطأ": "boto3_refresh_session.exceptions.BRSConnectionError",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_وارنينج": "boto3_refresh_session.exceptions.BRSWarning",
    "بوتو٣_ريفريش_سيشن_يكسيبتيونس_BRS_وارنينج_وارن": "boto3_refresh_session.exceptions.BRSWarning.warn",
}

BOTO3_REFRESH_SESSION_CONSTS = {
    "بوتو٣_ريفريش_سيشن_IOT_EXTRA_ينستاليد": "boto3_refresh_session.IOT_EXTRA_INSTALLED",
    "بوتو٣_ريفريش_سيشن_سيسيون_IOT_EXTRA_ينستاليد": "boto3_refresh_session.session.IOT_EXTRA_INSTALLED",
    "بوتو٣_ريفريش_سيشن_ميثودس_IOT_EXTRA_ينستاليد": "boto3_refresh_session.methods.IOT_EXTRA_INSTALLED",
    "بوتو٣_ريفريش_سيشن_ميثودس_يوت_IOT_EXTRA_ينستاليد": "boto3_refresh_session.methods.iot.IOT_EXTRA_INSTALLED",
    "بوتو٣_ريفريش_سيشن_وتيلس_IOT_EXTRA_ينستاليد": "boto3_refresh_session.utils.IOT_EXTRA_INSTALLED",
    "بوتو٣_ريفريش_سيشن_وتيلس_تيبينج_IOT_EXTRA_ينستاليد": "boto3_refresh_session.utils.typing.IOT_EXTRA_INSTALLED",
    "بوتو٣_ريفريش_سيشن_وتيلس_يكستراس_IOT_EXTRA_ينستاليد": "boto3_refresh_session.utils.extras.IOT_EXTRA_INSTALLED",
    "بوتو٣_ريفريش_سيشن_وتيلس_يكستراس_TYPE_تشيكينج": "boto3_refresh_session.utils.extras.TYPE_CHECKING",
    "بوتو٣_ريفريش_سيشن_وتيلس_ينتيرنال_IOT_EXTRA_ينستاليد": "boto3_refresh_session.utils.internal.IOT_EXTRA_INSTALLED",
}

IMPORT_MODULES = ['boto3_refresh_session', 'boto3_refresh_session.exceptions', 'boto3_refresh_session.methods', 'boto3_refresh_session.methods.custom', 'boto3_refresh_session.methods.iot', 'boto3_refresh_session.methods.sts', 'boto3_refresh_session.session', 'boto3_refresh_session.utils', 'boto3_refresh_session.utils.config', 'boto3_refresh_session.utils.extras', 'boto3_refresh_session.utils.internal', 'boto3_refresh_session.utils.typing']
IMPORT_CHECK = r"(?<![\w.])(?:boto3_refresh_session)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOTO3_REFRESH_SESSION_HELP = [
    "# boto3_refresh_session - مكتبة boto3_refresh_session للغة APL",
]

_BOTO3_REFRESH_SESSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boto3_refresh_session_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOTO3_REFRESH_SESSION_CONSTS:
        return BOTO3_REFRESH_SESSION_CONSTS[word]
    if word in BOTO3_REFRESH_SESSION_FUNCS:
        return BOTO3_REFRESH_SESSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOTO3_REFRESH_SESSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOTO3_REFRESH_SESSION_TOKEN.sub(_boto3_refresh_session_replace, text)
