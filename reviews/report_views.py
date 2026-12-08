from django.db.models import Avg, Count, F
from django.shortcuts import redirect, render
from .models import Genres, Ratings, Shows

def all_reviews(request):
    reviews = (Ratings.objects
               .select_related("user", "season__show__genre")
               .order_by("-rating_id"))
    return render(request, "reviews/all_reviews.html", {"reviews": reviews})

def my_reviews(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("/pick-user/?next=/my-reviews/")
    reviews = (Ratings.objects.filter(user_id=user_id)
               .select_related("season__show")
               .order_by("-rating_id"))
    return render(request, "reviews/my_reviews.html", {"reviews": reviews})

def dashboard(request):
    by_show = (Shows.objects.select_related("genre")
               .annotate(num_ratings=Count("seasons__ratings"),
                         avg_score=Avg("seasons__ratings__score"))
               .order_by(F("avg_score").desc(nulls_last=True)))
    by_genre = (Genres.objects
                .annotate(num_ratings=Count("shows__seasons__ratings"))
                .order_by("-num_ratings"))
    totals = Ratings.objects.aggregate(total=Count("rating_id"), overall_avg=Avg("score"))
    return render(request, "reviews/dashboard.html", {
        "by_show": by_show, "by_genre": by_genre, "totals": totals,
    })