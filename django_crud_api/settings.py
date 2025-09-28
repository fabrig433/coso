"""
Django settings for django_crud_api project.

Usando Django 5.2.6 como backend (API con MySQL).
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-8npq1vwes7$#las5pabldu$bcqvzr)os7%x)km^)_j8j7vmc+p'

DEBUG = True

ALLOWED_HOSTS = []

# -------------------------------------------------------------------
# Aplicaciones instaladas
# -------------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Terceros
    'corsheaders',                  # Necesario para la comunicación con React
    'rest_framework',
    'rest_framework.authtoken',     # Para la autenticación basada en tokens
    
    # Apps locales
    'tasks',
    'usuarios',
]

# -------------------------------------------------------------------
# Middleware
# -------------------------------------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # ¡CORRECCIÓN CLAVE AQUÍ! CORS DEBE IR LO MÁS ALTO POSIBLE
    'corsheaders.middleware.CorsMiddleware', 
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'django_crud_api.urls'

# -------------------------------------------------------------------
# Plantillas 
# -------------------------------------------------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [], 
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'django_crud_api.wsgi.application'

# -------------------------------------------------------------------
# Base de datos MySQL
# -------------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'barber_clase_v',
        'USER': 'root',
        'PASSWORD': 'Fabri_87',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

# -------------------------------------------------------------------
# Validadores de contraseña
# -------------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# -------------------------------------------------------------------
# Internacionalización
# -------------------------------------------------------------------
LANGUAGE_CODE = 'es'
TIME_ZONE = 'America/Argentina/Buenos_Aires'
USE_I18N = True
USE_TZ = True

# -------------------------------------------------------------------
# Archivos estáticos
# -------------------------------------------------------------------
STATIC_URL = 'static/'
 
# -------------------------------------------------------------------
# Configuración por defecto
# -------------------------------------------------------------------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# -------------------------------------------------------------------
# CORS (para que React pueda consumir la API)
# -------------------------------------------------------------------
# Permite peticiones de cualquier origen (necesario para localhost:3000)
CORS_ALLOW_ALL_ORIGINS = True 
 
# -------------------------------------------------------------------
# Django REST Framework
# -------------------------------------------------------------------
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication', # Autenticación principal
        'rest_framework.authentication.SessionAuthentication',
    ],
}