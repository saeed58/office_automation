from django import forms
from apps.letters.models import Letter


class LetterCreateForm(forms.ModelForm):

    class Meta:

        model = Letter

        fields = [
            "subject",
            "body",
            "sender_position",
        ]
