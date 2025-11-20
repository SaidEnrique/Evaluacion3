import os
from pathlib import Path
import environ

# --- CORRECCIÓN 1: EL ORDEN IMPORTA ---
# 1. Primero definimos BASE_DIR
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Luego inicializamos environ
env = environ.Env()

# 3. Finalmente leemos el archivo .env
environ.Env.read_env(os.path.join(BASE_DIR, '.env'))
# --------------------------------------

# Ahora env('SECRET_KEY') funcionará porque ya leyó el archivo
SECRET_KEY = env('SECRET_KEY')
DEBUG = env.bool('DEBUG', default=False)

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'ITID_Library.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'ITID_Library.wsgi.application'

# --- CORRECCIÓN 2: BASE DE DATOS FLEXIBLE ---
# En lugar de escribir todo el código de Oracle aquí, le decimos a Django:
# "Usa lo que diga la variable DATABASE_URL en el archivo .env"
DATABASES = {
    'default': env.db()
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
]

LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True
STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'