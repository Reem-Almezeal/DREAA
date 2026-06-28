from django.urls import path
from . import views

app_name = "fraud_reports"

urlpatterns = [
    path("", views.fraud_report_list, name="fraud_report_list"),
    path("create/", views.fraud_report_create, name="fraud_report_create"),
    path("<int:pk>/", views.fraud_report_detail, name="fraud_report_detail"),
    path("<int:pk>/edit/", views.fraud_report_update, name="fraud_report_update"),
    path("<int:pk>/delete/", views.fraud_report_delete, name="fraud_report_delete"),
]