from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-javohir-data-dev-key-change-in-production"

DEBUG = True

ALLOWED_HOSTS = [
    "*",
    "localhost",
    "127.0.0.1",
    "datajavokhir.pythonanywhere.com",
    "www.datajavokhir.pythonanywhere.com",
]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "portfolio",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "portfolio.context_processors.site_context",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "uz"
TIME_ZONE = "Asia/Tashkent"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

SUPPORTED_LANGS = ("uz", "ru", "en")
DEFAULT_LANG = "uz"

TELEGRAM_DM = "https://t.me/just_585"
TELEGRAM_DM_HANDLE = "@just_585"
TELEGRAM_CHANNEL = "https://t.me/code_with_javohir"
TELEGRAM_CHANNEL_HANDLE = "@code_with_javohir"
COURSES_URL = "https://codewith.pythonanywhere.com/courses/"
PHONE = "+998 90 446 42 49"
PHONE_TEL = "tel:+998904464249"
LINKEDIN = "https://www.linkedin.com/in/javohir-orziqulov-bab0161b3/"
GITHUB = "https://github.com/upworkjava-a11y"
HACKERRANK_SQL = "https://www.hackerrank.com/certificates/6709ae3325a3"
COURSERA_GDA = "https://www.coursera.org/account/accomplishments/professional-cert/ITO743HHQR53"
STUDENT_HACKERRANK_LOBAR = "https://www.hackerrank.com/certificates/34d964323082"
