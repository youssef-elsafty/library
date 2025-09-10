from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.views.generic import TemplateView
from django.views.i18n import set_language  # <== إضافة هذا السطر
from manage_library import views as library_views

# روابط لا تترجم
urlpatterns = [
    # الرابط المخصص لتغيير اللغة عبر Form
    path('i18n/setlang/', set_language, name='set_language'), # <== إضافة هذا السطر

    # رابط صفحة اختيار اللغة
    path('select-language/', TemplateView.as_view(template_name="select_language.html"), name="select_language"),
    # الرابط اللي بينفذ تغيير اللغة
    path('set-lang/<str:lang_code>/', library_views.set_language_and_redirect, name='set_language_and_redirect'),
]

# روابط مترجمة (صفحات الموقع)
urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('', include('manage_library.urls')),
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)