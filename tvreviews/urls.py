from django.urls import include, path

urlpatterns = [
    path("", include("reviews.urls")),
    path("", include("reviews.rating_urls")),
]