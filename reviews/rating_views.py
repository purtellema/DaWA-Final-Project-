from django.contrib import messages
from django.shortcuts import redirect, render

from .models import Users


def current_user(request):
    """The Users row picked on /pick-user/, or None."""
    user_id = request.session.get("user_id")
    if user_id is None:
        return None
    return Users.objects.filter(pk=user_id).first()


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