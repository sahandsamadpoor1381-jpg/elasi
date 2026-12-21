"""Local sandbox preview settings only; never use these settings in deployment."""
from pathlib import Path

from .base import *  # noqa: F403

SECRET_KEY = env("DJANGO_SECRET_KEY", default="local-preview-only-not-for-production")
DEBUG = True
ALLOWED_HOSTS = ["*"]
CSRF_TRUSTED_ORIGINS = ["http://localhost:3000", "http://127.0.0.1:3000", "https://*.e2b.app"]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": "/tmp/elasi-preview.sqlite3"}}
