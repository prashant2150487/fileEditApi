from django.urls.conf import include
from django.contrib import admin
from django.urls import path
from django.db import connections
from django.db.utils import OperationalError

try:
    connections["default"].cursor()
    print("\x1b[32mSuccessfully connected to the database!\x1b[0m")
except OperationalError:
    print("\x1b[31mFailed to connect to the database!\x1b[0m")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("authentication.urls")),
]
