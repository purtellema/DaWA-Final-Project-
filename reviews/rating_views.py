from django.contrib import messages
from django.db import IntegrityError, transaction
from django.db.models import F
from django.db.models.functions import Greatest
from django.shortcuts import get_object_or_404, redirect, render

from .forms import RatingForm
from .models import Ratings, Seasons, Shows, Users

# Where to go after saving or deleting. Change this to Person C's "My reviews" URL
# once that page is on GitHub.
AFTER_CHANGE = "/pick-user/"


def current_user(request):
    """The Users row picked on /pick-user/, or None."""
    user_id = request.session.get("user_id")
    if user_id is None:
        return None
    return Users.objects.filter(pk=user_id).first()


def need_login(request, message):
    messages.error(request, message)
    return redirect(f"/pick-user/?next={request.path}")


def pick_user(request):
    next_url = request.GET.get("next", "/pick-user/")
    if not next_url.startswith("/") or next_url.startswith("//"):
        next_url = "/pick-user/"

    if request.method == "POST":
        person = Users.objects.filter(pk=request.POST.get("user_id")).first()
        if person is None:
            messages.error(request, "Please pick one of the users in the list.")
        else:
            request.session["user_id"] = person.user_id
            messages.success(request, f"You are now {person.first_name} {person.last_name}.")
            return redirect(next_url)

    return render(request, "reviews/pick_user.html", {
        "users": Users.objects.order_by("first_name", "last_name"),
        "me": current_user(request),
    })


def rate_season(request, season_id):
    me = current_user(request)
    if me is None:
        return need_login(request, "Please pick who you are before rating.")
    season = get_object_or_404(Seasons.objects.select_related("show"), pk=season_id)

    existing = Ratings.objects.filter(user=me, season=season).first()
    if existing:
        messages.info(request, "You already rated this season, so you can edit it here.")
        return redirect(f"/ratings/{existing.rating_id}/edit/")

    form = RatingForm(request.POST or None, user=me, season=season)
    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                # Both changes belong together: the rating and the show's counter.
                Ratings.objects.create(
                    user=me,
                    season=season,
                    score=form.cleaned_data["score"],
                    review_text=form.cleaned_data["review_text"] or None,
                )
                #raise RuntimeError("failure test")   # remove the # to test the rollback
                Shows.objects.filter(pk=season.show_id).update(
                    rating_count=F("rating_count") + 1
                )
        except IntegrityError:
            messages.error(request, "That rating could not be saved because you already rated this season.")
        else:
            messages.success(request, f"Saved your rating for {season.show.show_name}, season {season.season_number}.")
            return redirect(AFTER_CHANGE)

    return render(request, "reviews/rate_form.html", {
        "form": form, "season": season, "me": me, "editing": False,
    })


def owned_rating(request, rating_id):
    """Returns (rating, None), or (None, a redirect) if not logged in or not the owner."""
    me = current_user(request)
    if me is None:
        return None, need_login(request, "Please pick who you are first.")
    rating = get_object_or_404(Ratings.objects.select_related("season__show"), pk=rating_id)
    if rating.user_id != me.user_id:
        messages.error(request, "You can only change your own reviews.")
        return None, redirect("/pick-user/")
    return rating, None


def edit_rating(request, rating_id):
    rating, bounce = owned_rating(request, rating_id)
    if bounce:
        return bounce
    form = RatingForm(request.POST or None,
                      initial={"score": rating.score, "review_text": rating.review_text or ""})
    if request.method == "POST" and form.is_valid():
        Ratings.objects.filter(pk=rating.pk).update(
            score=form.cleaned_data["score"],
            review_text=form.cleaned_data["review_text"] or None,
        )
        messages.success(request, "Your rating was updated.")
        return redirect(AFTER_CHANGE)
    return render(request, "reviews/rate_form.html", {
        "form": form, "season": rating.season, "me": current_user(request), "editing": True,
    })


def delete_rating(request, rating_id):
    rating, bounce = owned_rating(request, rating_id)
    if bounce:
        return bounce
    if request.method == "POST":
        with transaction.atomic():
            Ratings.objects.filter(pk=rating.pk).delete()
            Shows.objects.filter(pk=rating.season.show_id).update(
                rating_count=Greatest(F("rating_count") - 1, 0)
            )
        messages.success(request, "Your rating was deleted.")
        return redirect(AFTER_CHANGE)
    return render(request, "reviews/rating_delete.html", {"rating": rating})