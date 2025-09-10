# المسار: manage_library/context_processors.py

from .models import Notification
from django.utils.translation import gettext_lazy as _

def notifications_context(request):
    """
    Context processor to add notifications to the context of every request.
    """
    # جلب آخر 5 إشعارات مرتبة من الأحدث للأقدم
    notifications = Notification.objects.order_by('-created_at')[:5]
    return {'notifications': notifications}