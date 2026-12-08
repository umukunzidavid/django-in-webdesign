from django import forms
from .models import post, Profile, Tag
class PostForm(forms.ModelForm):
    class Meta:
        model = post
        fields=["title","content", "tags"]
        widgets = {
            "tags": forms.CheckboxSelectMultiple,
        }

class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ["name"]

class ProfileForm(forms.ModelForm):
     class Meta:
         model = Profile
         fields = ["bio", "location", "birth_date"]
         widgets = {
             "birth_date": forms.DateInput(attrs={"type": "date"}),
         }