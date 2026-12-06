from django import forms
from django.core.exceptions import ValidationError

from .models import Ratings


class RatingForm(forms.Form):
    score = forms.IntegerField(
        min_value=1,
        max_value=10,
        widget=forms.NumberInput(attrs={"class": "form-control", "style": "max-width:140px"}),
        error_messages={
            "required": "Please enter a score from 1 to 10.",
            "invalid": "The score must be a whole number from 1 to 10.",
            "min_value": "The score must be at least 1.",
            "max_value": "The score can be at most 10.",
        },
    )
    review_text = forms.CharField(
        required=False,
        max_length=2000,
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        error_messages={"max_length": "Please keep the review under 2000 characters."},
    )

    def __init__(self, *args, user=None, season=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user
        self.season = season

    def clean(self):
        cleaned = super().clean()
        # Only the create page passes user and season, so only it checks for a repeat.
        if self.user and self.season:
            if Ratings.objects.filter(user=self.user, season=self.season).exists():
                raise ValidationError("You have already rated this season. Edit your rating instead.")
        return cleaned