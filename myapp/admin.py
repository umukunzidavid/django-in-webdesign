from django.contrib import admin
from .models import post, Profile, Tag

# Register your models here.
admin.site.register(Profile)
admin.site.register(post)
admin.site.register(Tag)