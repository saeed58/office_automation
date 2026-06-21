from django import forms

from apps.organizations.models import Position
from apps.referrals.models import Referral


class ReferralCreateForm(forms.Form):
    to_position = forms.ModelChoiceField(
        queryset=Position.objects.filter(is_active=True),
        label="ارجاع به",
    )

    note = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 4}),
        label="توضیحات",
    )


class ReferralResponseForm(forms.Form):
    response_note = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 4}),
        label="توضیحات اقدام",
    )


class ReferralCancelForm(forms.Form):
    reason = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 4}),
        label="دلیل لغو",
    )
