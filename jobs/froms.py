from django import forms
from .models import Candidate

class ApplyForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['name', 'email', 'skills', 'resume']