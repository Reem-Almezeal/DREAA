from django.urls import path
from . import views

app_name = "calls"

urlpatterns = [
    path("new/", views.select_customer, name="select_customer"),
    path("new/<int:customer_id>/", views.create_call_request, name="create_call_request"),
    path("", views.call_requests_list, name="call_requests_list"),
    path("<int:pk>/waiting/", views.call_request_detail, name="call_request_detail"),
    path("<int:pk>/active/", views.active_call, name="active_call"),

    path("api/customer/incoming-calls/", views.customer_incoming_calls_api, name="api_incoming_calls"),
    path("api/customer/calls/<int:pk>/accept/", views.customer_accept_call_api, name="api_accept_call"),
    path("api/customer/calls/<int:pk>/reject/", views.customer_reject_call_api, name="api_reject_call"),
    path("api/calls/<int:pk>/status/", views.call_status_api, name="api_call_status"),
    path("<int:pk>/cancel/", views.cancel_call_request, name="cancel_call_request"),
    path("<int:pk>/test-accept/",views.test_accept_call,name="test_accept_call"),
    path("<int:pk>/end/", views.end_call_request, name="end_call_request"),
    path("history/", views.call_history, name="call_history"),
]