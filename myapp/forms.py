from django import forms
from .models import post, Profile
class PostForm(forms.ModelForm):
    class Meata:
        fields=["title","content"]