from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path("", RedirectView.as_view(url="/shows/", permanent=False)),
    path("shows/", views.browse_shows, name="browse_shows"),
    path("shows/<int:show_id>/", views.show_detail, name="show_detail"),
]

