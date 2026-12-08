from django.contrib import admin
from .models import post, Profile

# Register your models here.
admin.site.register(Profile)
admin.site.register(post)