from django.contrib import admin
from django.urls import path
from home import home, rasm

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home),
    path('rasm/', rasm)
]
