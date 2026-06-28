from django.contrib import admin
from .models import CallRequest, CallSession, CallLog

admin.site.register(CallRequest)
admin.site.register(CallSession)
admin.site.register(CallLog)