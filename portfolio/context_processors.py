from django.conf import settings


def site_context(request):
    return {
        "telegram_dm": settings.TELEGRAM_DM,
        "telegram_dm_handle": settings.TELEGRAM_DM_HANDLE,
        "telegram_channel": settings.TELEGRAM_CHANNEL,
        "telegram_channel_handle": settings.TELEGRAM_CHANNEL_HANDLE,
        "courses_url": settings.COURSES_URL,
        "phone": settings.PHONE,
        "phone_tel": settings.PHONE_TEL,
        "linkedin": settings.LINKEDIN,
        "github": settings.GITHUB,
        "hackerrank_sql": settings.HACKERRANK_SQL,
        "coursera_gda": settings.COURSERA_GDA,
        "student_hackerrank_lobar": settings.STUDENT_HACKERRANK_LOBAR,
        "supported_langs": settings.SUPPORTED_LANGS,
    }
