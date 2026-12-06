from django.urls import path

from . import rating_views

urlpatterns = [
    path("pick-user/", rating_views.pick_user, name="pick_user"),
    path("rate/<int:season_id>/", rating_views.rate_season, name="rate_season"),
    path("ratings/<int:rating_id>/edit/", rating_views.edit_rating, name="edit_rating"),
    path("ratings/<int:rating_id>/delete/", rating_views.delete_rating, name="delete_rating"),
]