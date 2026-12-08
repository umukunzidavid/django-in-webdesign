from myapp.views import hello
from django.urls import path
from . import views

urlpatterns =[
    path('',hello,name='hello'),
    path("posts/", views.post_list, name="post_list"),
    path("posts/<int:pk>/",
        views.post_detail, name="post_detail"),
    path("users/<int:user_id>/posts/",
        views.user_posts, name="user_posts"),
    path("users/<int:user_id>/posts/add/",
        views.post_create, name="post_create"),
    path("posts/<int:pk>/update/",
        views.post_update, name="post_update"),
    path("posts/<int:pk>/delete/",
        views.post_delete, name="post_delete"),
    path("users/", views.user_list,name="user_list"),
    path("tags/", views.tag_list, name="tag_list"),
    path("tags/add",views.tag_create, name="tag_create"),
    path("tags/<int:pk>", views.tag_detail, name="tag_detail"),
    ]