from django import forms
from .models import Itinerary

class ItineraryForm(forms.ModelForm):
    class Meta:
        model = Itinerary
        fields = ['title', 'details', 'destination']
        widgets = {
            'details': forms.Textarea(attrs={'rows': 4}),
        }
