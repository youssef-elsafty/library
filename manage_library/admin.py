from django.contrib import admin
from .models import *
from django.utils.translation import gettext_lazy as _


admin.site.register(Category)
admin.site.register(Book)
