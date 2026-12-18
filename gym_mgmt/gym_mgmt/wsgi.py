
import os
import sys
from pathlib import Path

# Get the outer project directory containing manage.py
BASE_DIR = Path(__file__).resolve().parent.parent

# Add project directory to Python path
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# Set Django settings
os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'gym_mgmt.settings'
)

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()

from django.conf import settings

print("DJANGO SETTINGS:", os.environ.get("DJANGO_SETTINGS_MODULE"))
print("DATABASE ENGINE:", settings.DATABASES['default']['ENGINE'])
