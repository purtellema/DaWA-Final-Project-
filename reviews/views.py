from django.shortcuts import render

from django.db.models import Avg
from django.shortcuts import get_object_or_404, render
from .models import Genres, Ratings, Seasons, Shows


def _current_user_name(request):
    first = request.session.get("first_name")
    last = request.session.get("last_name")
    if first and last:
        return f"{first} {last}"
    return request.session.get("user_name")


def browse_shows(request):
    genres = Genres.objects.all().order_by("genre_name")
    selected_genre = request.GET.get("genre", "")

    shows = (
        Shows.objects.select_related("genre")
        .annotate(avg_score=Avg("seasons__ratings__score"))
        .order_by("show_name")
    )

    if selected_genre:
        shows = shows.filter(genre__genre_id=selected_genre)

    context = {
        "shows": shows,
        "genres": genres,
        "selected_genre": str(selected_genre),
        "current_user_name": _current_user_name(request),
    }
    return render(request, "reviews/browse_shows.html", context)


def show_detail(request, show_id):
    show = get_object_or_404(Shows.objects.select_related("genre"), pk=show_id)

    seasons = (
        Seasons.objects.filter(show=show)
        .annotate(avg_score=Avg("ratings__score"))
        .order_by("season_number")
    )

    reviews = (
        Ratings.objects.filter(season__show=show)
        .select_related("user", "season")
        .order_by("-rating_id")
    )

    overall_avg = reviews.aggregate(avg=Avg("score"))["avg"]

    context = {
        "show": show,
        "seasons": seasons,
        "reviews": reviews,
        "overall_avg": overall_avg,
        "current_user_name": _current_user_name(request),
    }
    return render(request, "reviews/show_detail.html", context)
