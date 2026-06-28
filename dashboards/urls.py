from django.urls import path
from . import views

app_name = "dashboards"

urlpatterns = [
    path("employee/", views.employee_dashboard, name="employee_dashboard"),
    path("supervisor/", views.supervisor_dashboard, name="supervisor_dashboard"),
    path("sama/", views.sama_dashboard, name="sama_dashboard"),
]