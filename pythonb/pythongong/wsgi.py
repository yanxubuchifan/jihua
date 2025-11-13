"""
WSGI config for pythongong project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/



pip3.10 install pymysql
pip3.10 install gunicorn
pip3.10 install pyOpenSSL



重启服务，找到8000  kill
netstat -tulpn
kill -9 12345














"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pythongong.settings')

application = get_wsgi_application()
