from django.urls import path
from . import views

app_name = "followups"

urlpatterns = [
    path("", views.followup_list, name="followup_list"),
    path("create/", views.followup_create, name="followup_create"),
    path("<int:pk>/", views.followup_detail, name="followup_detail"),
    path("<int:pk>/edit/", views.followup_update, name="followup_update"),
    path("<int:pk>/delete/", views.followup_delete, name="followup_delete"),
    path("<int:pk>/close/", views.close_followup, name="close_followup"),
]