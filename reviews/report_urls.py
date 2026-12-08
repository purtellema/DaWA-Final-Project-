from django.urls import path
from . import report_views

urlpatterns = [
    path("reviews/", report_views.all_reviews, name="all_reviews"),
    path("my-reviews/", report_views.my_reviews, name="my_reviews"),
    path("dashboard/", report_views.dashboard, name="dashboard"),
]