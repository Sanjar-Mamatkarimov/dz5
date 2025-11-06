from django.contrib import admin

# Register your models here.
from apps.settings.models import Settings
admin.site.register(Settings)