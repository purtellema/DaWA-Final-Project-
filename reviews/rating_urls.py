from django.urls import path

from . import rating_views

urlpatterns = [
    path("pick-user/", rating_views.pick_user, name="pick_user"),
]