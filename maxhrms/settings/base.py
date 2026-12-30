"""
base.py — Main Django settings for Maxhrms
"""

import os
import sys
from datetime import timedelta
from os.path import join
from pathlib import Path

import environ
from django.contrib.messages import constants as messages
from django.core.files.storage import FileSystemStorage

# ========================================
# BASE PATH & ENVIRONMENT CONFIGURATION
# ========================================
BASE_DIR = Path(__file__).resolve().parent.parent.parent

env = environ.Env(
    DEBUG=(bool, True),
    SECRET_KEY=(str, "django-insecure-default-key"),
    ALLOWED_HOSTS=(list, ["*"]),
    CSRF_TRUSTED_ORIGINS=(list, ["http://localhost:8000"]),
    SECURE_SSL_REDIRECT=(bool, False),
)

# Existing process environment (Compose, systemd, CI) wins over .env values.
env.read_env(os.path.join(BASE_DIR, ".env"), overwrite=False)

# ========================================
# CORE DJANGO SETTINGS
# ========================================
SECRET_KEY = env("SECRET_KEY")
DEBUG = env("DEBUG")
ALLOWED_HOSTS = env("ALLOWED_HOSTS")
CSRF_TRUSTED_ORIGINS = env("CSRF_TRUSTED_ORIGINS")
# Trust X-Forwarded-Proto from the reverse proxy (Cloudflare Tunnel / nginx)
# so build_absolute_uri() emits https:// for the public domain. Inert when the
# header is absent (direct LAN access).
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
MAXHRMS_ENV = env("MAXHRMS_ENV", default="")

# --- License activation (offline Ed25519-signed keys) ---
LICENSE_REQUIRED = env.bool("LICENSE_REQUIRED", default=True)
LICENSE_TRIAL_DAYS = env.int("LICENSE_TRIAL_DAYS", default=30)
LICENSE_GRACE_DAYS = env.int("LICENSE_GRACE_DAYS", default=14)
# Directory for install_id / state.json / license.lic — must persist
# across deploys. Defaults to MEDIA_ROOT/license inside the app.
LICENSE_DIR = env("LICENSE_DIR", default=None)
REDIS_URL = env("REDIS_URL", default=None)

# Default site ID for django.contrib.sites framework.
SITE_ID = 1

THEME_APP = "maxhrms_theme"

INSTALLED_APPS = [
    # Default Django apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sites",
    # Third-party apps
    "notifications",
    "mathfilters",
    "corsheaders",
    "simple_history",
    "django_filters",
    "widget_tweaks",
    "auditlog",
    "django_apscheduler",
    "axes",
    "rest_framework",
    "rest_framework_simplejwt",
    # Backs /auth/logout/ and BLACKLIST_AFTER_ROTATION. Without it a
    # refresh token stays valid for its full lifetime after logout, and
    # rotation silently leaves every superseded token usable.
    "rest_framework_simplejwt.token_blacklist",
    "drf_yasg",
    # Core Maxhrms apps
    "maxhrms_auth",
    THEME_APP,
    "base",
    "license",
    "employee",
    "recruitment",
    "leave",
    "pms",
    "onboarding",
    "asset",
    "attendance",
    "payroll",
    "accessibility",
    "maxhrms_audit",
    "maxhrms_widgets",
    "maxhrms_crumbs",
    "maxhrms_documents",
    "maxhrms_views",
    "maxhrms_automations",
    "maxhrms_api",
    "biometric",
    "helpdesk",
    "offboarding",
    "maxhrms_backup",
    "project",
    "maxhrms_meet",
    "report",
    "whatsapp",
    "maxhrms_ldap",
    "maxhrms_dbtemplate",
    "maxhrms_tour",
    "master_import",
]

# ========================================
# REST FRAMEWORK CONFIGURATION
# ========================================

REST_FRAMEWORK = {
    "DEFAULT_FILTER_BACKENDS": ["django_filters.rest_framework.DjangoFilterBackend"],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "DEFAULT_AUTHENTICATION_CLASSES": (
        # Subclasses JWTAuthentication to also set the company ContextVar that
        # MaxhrmsCompanyManager scopes on. CompanyMiddleware cannot do it for
        # API calls: middleware runs before DRF resolves the token, so it sees
        # AnonymousUser and returns early, leaving queries unscoped. See
        # maxhrms_api/authentication.py.
        "maxhrms_api.authentication.TenantScopedJWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "PAGE_SIZE": 20,
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
        "rest_framework.throttling.ScopedRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        # django-axes already locks an account after AXES_FAILURE_LIMIT bad
        # passwords, but it counts failures only: a caller can hammer the
        # login endpoint with valid credentials, or any authenticated
        # endpoint at any rate, without tripping it. These bound that.
        #
        # Deliberately generous. The point is to stop enumeration and
        # runaway clients, not to police normal use -- the HR UI itself is
        # a heavy API consumer, and a limit that fires during ordinary work
        # gets raised until it is meaningless.
        "anon": env("THROTTLE_ANON", default="60/min"),
        "user": env("THROTTLE_USER", default="600/min"),
        # Login is the one unauthenticated write path. Tighter, because a
        # successful-login flood is how you mint tokens in bulk.
        "login": env("THROTTLE_LOGIN", default="12/min"),
        # Export and import walk whole tables and build files; a handful a
        # minute is well past what a person does.
        "bulk": env("THROTTLE_BULK", default="6/min"),
    },
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
    # Mobile clients cannot ask a person to sign in every hour, so login now
    # returns a refresh token and /auth/refresh/ exchanges it. 30 days is the
    # ordinary choice for a phone app; it is safe to make it this long only
    # because of the two settings below plus CHECK_REVOKE_TOKEN.
    "REFRESH_TOKEN_LIFETIME": timedelta(days=30),
    # Each refresh returns a *new* refresh token and blacklists the one just
    # used. A stolen refresh token is therefore good for one use, and the
    # moment the legitimate client refreshes again the theft breaks the chain
    # visibly instead of granting 30 days of silent access.
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    # Embeds a hash of the user's password in each token and rejects the
    # token once the stored hash no longer matches, so changing or resetting
    # a password revokes every token issued before it. Without this an
    # access token stays valid for its full hour after a password reset,
    # which is the one window a compromised account cannot be closed --
    # there is no blacklist for access tokens. /auth/logout/ blacklists the
    # refresh token, and the refresh endpoint re-checks this claim, so a
    # password change stops the chain at the next exchange as well.
    "CHECK_REVOKE_TOKEN": True,
}

SWAGGER_SETTINGS = {
    "SECURITY_DEFINITIONS": {
        "Bearer": {
            "type": "apiKey",
            "name": "Authorization",
            "in": "header",
            "description": "Enter your Bearer token here",
        },
        "Basic": {"type": "basic", "description": "Basic authentication."},
    },
    "SECURITY": [{"Bearer": []}, {"Basic": []}],
}

APSCHEDULER_DATETIME_FORMAT = "N j, Y, f:s a"

APSCHEDULER_RUN_NOW_TIMEOUT = 25  # Seconds

# ========================================
# MIDDLEWARE
# ========================================
MIDDLEWARE = [
    # First, so every log line emitted while handling the request -- including
    # ones from middleware below -- carries the correlation id.
    "maxhrms.observability.RequestIDMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "license.middleware.LicenseMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.middleware.gzip.GZipMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "simple_history.middleware.HistoryRequestMiddleware",
    "maxhrms.maxhrms_middlewares.DefaultLanguageMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Maxhrms-specific middlewares
    "base.middleware.CompanyMiddleware",
    "base.middleware.ForcePasswordChangeMiddleware",
    "base.middleware.TwoFactorAuthMiddleware",
    "accessibility.middlewares.AccessibilityMiddleware",
    "maxhrms.maxhrms_middlewares.MethodNotAllowedMiddleware",
    "maxhrms.maxhrms_middlewares.SVGSecurityMiddleware",
    "maxhrms.maxhrms_middlewares.MissingParameterMiddleware",
    "maxhrms.maxhrms_middlewares.BulkDeleteSummaryMiddleware",
    "maxhrms.maxhrms_middlewares.ExportDownloadCookieMiddleware",
    "maxhrms.maxhrms_middlewares.ExportOptionsMiddleware",
    "auditlog.middleware.AuditlogMiddleware",
    # Last: needs request.user from AuthenticationMiddleware, and
    # converts a PermissionDenied from the Axes backend into the
    # lockout response.
    "axes.middleware.AxesMiddleware",
]

ROOT_URLCONF = "maxhrms.urls"

# ========================================
# DATABASE CONFIGURATION
# ========================================
if env("DATABASE_URL", default=None):
    DATABASES = {"default": env.db()}
else:
    _db_engine = env("DB_ENGINE", default="django.db.backends.sqlite3")
    DATABASES = {
        "default": {
            "ENGINE": _db_engine,
            "NAME": env("DB_NAME", default=os.path.join(BASE_DIR, "TestDB.sqlite3")),
            "USER": env("DB_USER", default=""),
            "PASSWORD": env("DB_PASSWORD", default=""),
            "HOST": env("DB_HOST", default=""),
            "PORT": env("DB_PORT", default=""),
            # sqlite uses "timeout" (busy wait); psycopg2 wants "connect_timeout"
            "OPTIONS": (
                {"timeout": 30}
                if "sqlite" in _db_engine
                else {"connect_timeout": 30}
            ),
        }
    }

# SQLite: enable WAL so reads (list/search) don't block session writes from
# concurrent requests like notification polling.
from django.db.backends.signals import connection_created


def _configure_sqlite_connection(sender, connection, **kwargs):
    if connection.vendor != "sqlite":
        return
    with connection.cursor() as cursor:
        cursor.execute("PRAGMA journal_mode=WAL;")
        cursor.execute("PRAGMA synchronous=NORMAL;")
        cursor.execute("PRAGMA busy_timeout=30000;")


connection_created.connect(_configure_sqlite_connection)

# ========================================
# CACHE (optional Redis when REDIS_URL is set)
# ========================================
# Fresh clones / runserver keep Django's default LocMem cache.
# Docker Compose sets REDIS_URL so the Redis service is actually used
# (requires django-redis in requirements.txt).
if REDIS_URL:
    CACHES = {
        "default": {
            "BACKEND": "django_redis.cache.RedisCache",
            "LOCATION": REDIS_URL,
            "OPTIONS": {
                "CLIENT_CLASS": "django_redis.client.DefaultClient",
            },
            "KEY_PREFIX": "maxhrms",
        }
    }

# ========================================
# STATIC & MEDIA FILES
# ========================================
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

# Built VitePress documentation site, served at /docs/ by maxhrms.urls.docs_view.
# The dist folder is a build artifact (not in git): produced by `npm run
# docs:build`, the docs/ Dockerfile, or the Dockerfile's docs stage. When the
# directory is absent the /docs/ view redirects to the GitHub docs folder.
DOCS_ROOT = env(
    "DOCS_ROOT", default=os.path.join(BASE_DIR, "docs", ".vitepress", "dist")
)
# STATICFILES_STORAGE = "whitenoise.storage.CompressedStaticFilesStorage"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}

MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media/")

# ========================================
# AUTHENTICATION & SECURITY
# ========================================
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
    },
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

AUTH_USER_MODEL = "maxhrms_auth.MaxhrmsUser"

X_FRAME_OPTIONS = "SAMEORIGIN"

# ========================================
# TEMPLATES
# ========================================
_TEMPLATE_LOADERS = [
    "maxhrms_dbtemplate.loaders.Loader",
    ("django.template.loaders.filesystem.Loader", [BASE_DIR / THEME_APP / "templates"]),
    "django.template.loaders.app_directories.Loader",
    ("django.template.loaders.filesystem.Loader", [BASE_DIR / "templates"]),
]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": False,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.template.context_processors.i18n",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                # Maxhrms dynamic context processors
                "maxhrms.config.get_MENUS",
                "base.context_processors.maxhrms_version",
                "base.context_processors.get_companies",
                "base.context_processors.white_labelling_company",
                "base.context_processors.doc_base_url",
                "base.context_processors.resignation_request_enabled",
                "base.context_processors.timerunner_enabled",
                "base.context_processors.intial_notice_period",
                "base.context_processors.check_candidate_self_tracking",
                "base.context_processors.check_candidate_self_tracking_rating",
                "base.context_processors.get_default_probation_period",
                "base.context_processors.get_initial_prefix",
                "base.context_processors.biometric_app_exists",
                "base.context_processors.enable_late_come_early_out_tracking",
                "base.context_processors.enable_profile_edit",
                "base.context_processors.export_access_enabled",
                "base.context_processors.navbar_languages",
                "base.context_processors.first_day_of_week",
                "base.context_processors.has_branches",
                "maxhrms_tour.context_processors.pending_tours_flag",
                "maxhrms_crumbs.context_processors.breadcrumbs",
                "license.context_processors.license_context",
            ],
            "loaders": [("django.template.loaders.cached.Loader", _TEMPLATE_LOADERS)],
        },
    },
]

WSGI_APPLICATION = "maxhrms.wsgi.application"

# ========================================
# INTERNATIONALIZATION
# ========================================
LANGUAGE_CODE = env("LANGUAGE_CODE", default="id")
APP_NAME = env("APP_NAME", default="MAX HRMS")
TIME_ZONE = env("TIME_ZONE", default="Asia/Jakarta")
# First day of the week for calendar-week ranges such as the Quick Date
# "This Week" / "Last Week": 0 = Sunday, 1 = Monday ... 6 = Saturday.
# Monday matches the attendance dashboard and the other week filters.
# Read as text: an empty or invalid value falls back to Monday (see week_start).
MAXHRMS_FIRST_DAY_OF_WEEK = env("MAXHRMS_FIRST_DAY_OF_WEEK", default="1")
USE_I18N = True
USE_TZ = True

LANGUAGES = (
    ("en", "English (US)"),
    ("id", "Bahasa Indonesia"),
    ("de", "Deutsch"),
    ("es", "Español"),
    ("fr", "Français"),
    ("ar", "العربية"),
    ("pt-br", "Português (Brasil)"),
    ("zh-hans", "简体中文"),
    ("zh-hant", "繁體中文"),
    ("it", "Italian"),
    ("tr", "Turkish"),
    ("uk", "Українська"),
    ("ro", "Română"),
    ("ru", "Русский"),
)

LOCALE_PATHS = [join(BASE_DIR, "maxhrms", "locale")]

# ========================================
# LOGGING, MESSAGES, OTHER GLOBALS
# ========================================
# There are ~79 getLogger() call sites and, until now, no LOGGING config, so all
# of them fell through to Django's defaults: unstructured, uncorrelated, and in
# production nothing but gunicorn's access log. JSON when DEBUG is off so log
# aggregators can parse it; human-readable locally.
from maxhrms.observability import build_logging_config  # noqa: E402

LOGGING = build_logging_config(
    debug=DEBUG, level=env("DJANGO_LOG_LEVEL", default="INFO")
)

# Error tracking. Does nothing unless SENTRY_DSN is set, so an open-source
# install sends nothing anywhere by default. PII is scrubbed in before_send
# rather than trusting the receiving project's config -- a stack trace here can
# hold salaries, bank details and reset tokens.
from maxhrms.__version__ import __version__ as _maxhrms_version  # noqa: E402
from maxhrms.observability import init_sentry  # noqa: E402

SENTRY_DSN = env("SENTRY_DSN", default="")
init_sentry(
    dsn=SENTRY_DSN,
    environment=MAXHRMS_ENV or ("development" if DEBUG else "production"),
    release=_maxhrms_version,
    traces_sample_rate=env.float("SENTRY_TRACES_SAMPLE_RATE", default=0.0),
)

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

MESSAGE_TAGS = {
    messages.DEBUG: "oh-alert--warning",
    messages.INFO: "oh-alert--info",
    messages.SUCCESS: "oh-alert--success",
    messages.WARNING: "oh-alert--warning",
    messages.ERROR: "oh-alert--danger",
}

LOGIN_URL = "/login"
SIMPLE_HISTORY_REVERT_DISABLED = True

DJANGO_NOTIFICATIONS_CONFIG = {
    "USE_JSONFIELD": True,
    "SOFT_DELETE": True,
    "USE_WATCHED": True,
    "NOTIFICATIONS_STORAGE": "notifications.storage.DatabaseStorage",
    "TEMPLATE": "notifications.html",
}

# ========================================
# MAXHRMS-SPECIFIC SETTINGS
# ========================================
WHITE_LABELLING = False
NESTED_SUBORDINATE_VISIBILITY = False
TWO_FACTORS_AUTHENTICATION = False
# When True, /ready/ returns 503 until run_scheduler has registered jobs.
# Off by default so Docker CI (web without the scheduler service) still passes.
MAXHRMS_REQUIRE_SCHEDULER = env.bool("MAXHRMS_REQUIRE_SCHEDULER", default=False)
# Days of scheduler job-run history (django_apscheduler's DjangoJobExecution)
# kept by the daily trim_scheduler_history job; older rows are deleted.
MAXHRMS_SCHEDULER_HISTORY_DAYS = env.int("MAXHRMS_SCHEDULER_HISTORY_DAYS", default=7)

SIDEBARS = [
    "employee",
    "attendance",
    "leave",
    "payroll",
    "recruitment",
    "onboarding",
    "offboarding",
    "pms",
    "project",
    "asset",
    "helpdesk",
    "report",
]

# Audit logging is opt-in: the maxhrms_audit app registers models explicitly
# through its registry, driven by AuditModelConfig and a default whitelist
# (Employee, EmployeeWorkInformation, EmployeeBankDetails).
AUDITLOG_INCLUDE_ALL_MODELS = False
AUDITLOG_EXCLUDE_TRACKING_MODELS = (
    # "<app_name>",
    # "<app_name>.<model>"
)

EMAIL_BACKEND = "base.backends.ConfiguredEmailBackend"

"""
DB_INIT_PASSWORD: str

The password used for database setup and initialization. This password is a
48-character alphanumeric string generated using a UUID to ensure high entropy and security.
"""
DB_INIT_PASSWORD = env(
    "DB_INIT_PASSWORD", default="d3f6a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d"
)

# ========================================
# PERMISSIONS / CUSTOM LOGIC
# ========================================
# When True, group permissions are scoped per company via
# base.models.CompanyGroupAssignment (resolved by CompanyScopedBackend).
# When False, legacy behavior: user.groups grant permissions globally.
# Instant rollback switch: set the COMPANY_SCOPED_PERMISSIONS env var to False.
COMPANY_SCOPED_PERMISSIONS = env.bool("COMPANY_SCOPED_PERMISSIONS", default=True)

# Whether new Python tax formulas can be created, saved or test-run. Off by
# default: a formula is code that runs on the server for every payslip, so it is
# opt-in. Formulas already stored keep being evaluated either way, so turning
# this off never stops a payroll run; it only stops new code going in.
MAXHRMS_ALLOW_PYTHON_TAX_FORMULAS = env.bool(
    "MAXHRMS_ALLOW_PYTHON_TAX_FORMULAS", default=False
)

NO_PERMISSION_MODALS = [
    "companygroupassignment",
    "historicalbonuspoint",
    "assetreport",
    "assetdocuments",
    "returnimages",
    "holiday",
    "companyleave",
    "historicalavailableleave",
    "historicalleaverequest",
    "historicalleaveallocationrequest",
    "leaverequestconditionapproval",
    "historicalcompensatoryleaverequest",
    "employeepastleaverestrict",
    "overrideleaverequests",
    "historicalrotatingworktypeassign",
    "employeeshiftday",
    "historicalrotatingshiftassign",
    "historicalworktyperequest",
    "historicalshiftrequest",
    "multipleapprovalmanagers",
    "attachment",
    "announcementview",
    "emaillog",
    "driverviewed",
    "dashboardemployeecharts",
    "attendanceallowedip",
    "tracklatecomeearlyout",
    "historicalcontract",
    "overrideattendance",
    "overrideleaverequest",
    "overrideworkinfo",
    "multiplecondition",
    "historicalpayslip",
    "reimbursementmultipleattachment",
    "workrecord",
    "historicalticket",
    "skill",
    "historicalcandidate",
    "rejectreason",
    "historicalrejectedcandidate",
    "rejectedcandidate",
    "stagefiles",
    "stagenote",
    "questionordering",
    "recruitmentsurveyordering",
    "recruitmentsurveyanswer",
    "recruitmentgeneralsetting",
    "resume",
    "recruitmentmailtemplate",
    "profileeditfeature",
]

FILE_STORAGE = FileSystemStorage(location="csv_tmp/")

MAXHRMS_DATE_FORMATS = {
    "DD/MM/YY": "%d/%m/%y",
    "DD-MM-YYYY": "%d-%m-%Y",
    "DD.MM.YYYY": "%d.%m.%Y",
    "DD/MM/YYYY": "%d/%m/%Y",
    "MM/DD/YYYY": "%m/%d/%Y",
    "YYYY-MM-DD": "%Y-%m-%d",
    "YYYY/MM/DD": "%Y/%m/%d",
    "MMMM D, YYYY": "%B %d, %Y",
    "DD MMMM, YYYY": "%d %B, %Y",
    "MMM. D, YYYY": "%b. %d, %Y",
    "D MMM. YYYY": "%d %b. %Y",
    "dddd, MMMM D, YYYY": "%A, %B %d, %Y",
}

MAXHRMS_TIME_FORMATS = {
    "hh:mm A": "%I:%M %p",  # 12-hour format
    "HH:mm": "%H:%M",  # 24-hour format
    "HH:mm:ss.SSSSSS": "%H:%M:%S.%f",  # 24-hour format with seconds and microseconds
}

BIO_DEVICE_THREADS = {}

DYNAMIC_URL_PATTERNS = []

APP_URLS = [
    "base.urls",
    "employee.urls",
]

APPS = [
    "auth",
    "base",
    "employee",
    "maxhrms_documents",
    "maxhrms_automations",
]

# ========================================
# LDAP CONFIGURATION (Default)
# ========================================
AUTH_LDAP_SERVER_URI = env("AUTH_LDAP_SERVER_URI", default="ldap://127.0.0.1:389")
AUTH_LDAP_BIND_DN = env("AUTH_LDAP_BIND_DN", default="cn=admin,dc=maxhrms,dc=com")
AUTH_LDAP_BIND_PASSWORD = env("AUTH_LDAP_BIND_PASSWORD", default="")

AUTH_LDAP_USER_ATTR_MAP = {
    "first_name": "givenName",
    "last_name": "sn",
    "email": "mail",
}

# Default LDAP settings
DEFAULT_LDAP_CONFIG = {
    "LDAP_SERVER": env("LDAP_SERVER", default="ldap://127.0.0.1:389"),
    "BIND_DN": env("BIND_DN", default="cn=admin,dc=maxhrms,dc=com"),
    "BIND_PASSWORD": env("BIND_PASSWORD", default=""),
    "BASE_DN": env("BASE_DN", default="ou=users,dc=maxhrms,dc=com"),
}

# CompanyScopedBackend subclasses ModelBackend; it behaves identically while
# COMPANY_SCOPED_PERMISSIONS is False. It must REPLACE ModelBackend (Django
# unions grants across backends, so listing both would keep global perms).
AUTHENTICATION_BACKENDS = [
    # MUST be first: AxesStandaloneBackend short-circuits authenticate() for a
    # locked-out user, so any backend listed ahead of it would still verify the
    # password and let an attacker keep testing credentials.
    "axes.backends.AxesStandaloneBackend",
    "base.auth_backends.CompanyScopedBackend",
    # "django_auth_ldap.backend.LDAPBackend",
]

AUTH_LDAP_ALWAYS_UPDATE_USER = True

# ========================================
# BRUTE-FORCE PROTECTION (django-axes)
# ========================================
# The login view previously accepted unlimited attempts: no counter, no
# lockout, no delay, and no rate limiting at the proxy either.
#
# Lock on the (username, IP) pair rather than IP alone -- IP-only locks out
# everyone behind a shared NAT when one account is attacked, and username-only
# lets an attacker lock a known user out on purpose (a denial-of-service).
AXES_FAILURE_LIMIT = env.int("AXES_FAILURE_LIMIT", default=5)
AXES_COOLOFF_TIME = timedelta(minutes=env.int("AXES_COOLOFF_MINUTES", default=30))
AXES_LOCKOUT_PARAMETERS = [["username", "ip_address"]]
AXES_RESET_ON_SUCCESS = True
# Count only real failures; a lockout response is not itself a new attempt.
AXES_LOCKOUT_TEMPLATE = None
AXES_ENABLE_ADMIN = True
# Behind nginx the client IP is in X-Forwarded-For, but a client can write
# that header too. maxhrms/client_ip.py believes it only for a connection from
# one of these reverse proxies (IPs, CIDR ranges or hostnames; the Docker setup
# uses "nginx"), reading the entry the proxy itself appended. Empty: no proxy,
# the header is ignored. Also used for the attendance office-IP restriction.
MAXHRMS_TRUSTED_PROXIES = env.list("MAXHRMS_TRUSTED_PROXIES", default=[])
AXES_CLIENT_IP_CALLABLE = "maxhrms.client_ip.client_ip"


# ========================================
# PRODUCTION SECURITY GATES
# ========================================
# Fail closed when DEBUG=False or MAXHRMS_ENV=production. Local DEBUG=True
# tutorials keep insecure-but-documented defaults for open-source onboarding.
from maxhrms.settings.security import (  # noqa: E402
    apply_secure_defaults,
    is_production_mode,
    validate_production_secrets,
)

IS_PRODUCTION = is_production_mode(DEBUG, MAXHRMS_ENV)

if IS_PRODUCTION:
    validate_production_secrets(SECRET_KEY, ALLOWED_HOSTS, DB_INIT_PASSWORD)

if IS_PRODUCTION:
    # Same switch as the secrets gate above: MAXHRMS_ENV=production must not
    # pass secret validation and then ship insecure cookies because DEBUG was
    # left on.
    globals().update(apply_secure_defaults(env, DEBUG))

# Idle-session timeout. Django's default is a fixed two weeks from login;
# saving the session on every request turns SESSION_COOKIE_AGE into an
# inactivity window instead, which is what access-control audits ask for.
SESSION_COOKIE_AGE = env.int("SESSION_COOKIE_AGE", default=12 * 60 * 60)
SESSION_SAVE_EVERY_REQUEST = True

# Rate limiting is production protection, not behaviour the rest of the suite
# should have to work around. Throttle counters live in the cache keyed by
# client IP, and the test client always presents the same one, so every login
# the suite makes accumulates into a single bucket: with six API test modules
# logging in, later tests fail with 429 for reasons unrelated to what they
# assert.
#
# Disabling the rates here rather than clearing the cache per test keeps the
# mechanism in one place. maxhrms_api/tests/test_throttling.py still proves
# the throttles work, because it sets its own rate on
# SimpleRateThrottle.THROTTLE_RATES -- the class attribute the throttle
# actually reads -- rather than relying on these settings.
if "test" in sys.argv:
    REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"] = {
        scope: None for scope in REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]
    }
