from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from .models import post,Tag,Profile
from .forms import PostForm,TagForm,ProfileForm

# Create your views here.
def hello(request):
    return render(request,'myapp/base.html')
def post_list(request):
    posts = post.objects.select_related("author")
    context={"posts": posts}
    return render(request,"myapp/post_list.html", context)
def user_posts(request, user_id):
    author = get_object_or_404(User, pk=user_id)
    posts = author.posts.all()
    context = {"author": author, "posts": posts}
    return render(request, "myapp/user_posts.html", context)
def post_detail(request, pk):
    Post = get_object_or_404(post, pk=pk)
    context = {"Post": Post}
    return render(request, "myapp/post_detail.html", context)
def post_create(request, user_id):
    author = get_object_or_404(User, pk=user_id)
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            Post = form.save(commit=False)
            Post.author = author
            Post.save()
            Post.save_m2m()
            return redirect("post_detail", pk=Post.pk)
    else:
        form =PostForm()

    context = {"form": form, "action": "write", "author": author}
    return render(request, "myapp/post_form.html", context)
def post_update(request, pk):
    Post = get_object_or_404(post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=Post)
        if form.is_valid():
            form.save()
            return redirect("post_detail", pk=Post.pk)
    else:
        form = PostForm(instance=Post)

    context = {"form": form, "action": "Update", "author": Post.author}
    return render(request, "myapp/post_form.html", context)
def post_delete(request, pk):
    Post = get_object_or_404(post,pk=pk)
    if request.method =="POST":
        author_id= Post.author.pk 
        Post.delete()
        return redirect("user_posts", user_id=author_id)
    context = {"post": Post}
    return render(request, "myapp/post_delete.html", context)
       
def user_list(request):
    users = User.objects.all()
    return  render(request, "myapp/user_list.html", {" users": users}) 
def tag_list(request):
    tags = Tag.objects.all()
    return render(request, "myapp/tag_list.html", {"tags": tags})

def tag_create(request):
    if request.method =="POST":
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tag_list")
    else:
        form = TagForm()
    return render(request, "myapp/tag_form.html",{"form": form})
def tag_detail(request, pk):
    tag=get_object_or_404(Tag, pk=pk)
    posts = tag.posts.select_related("author")
    context = {"tag": tag, "posts": posts}
    return render(request, "myapp/tag_detail.html", context)    

def home(request):
    return render(request, "myapp/home.html")

def user_list(request):
    users = User.objects.select_related("profile")
    users = users.order_by("username")
    return render(request, "myapp/user_list.html", {"users" : users})
def profile_create(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if hasattr(user, "profile"): 
        return redirect("profile_detail", pk=user.profile.pk)
    if request.method == "POST":
        form = ProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = user 
            profile.save()
            return redirect("profile_detail", pk=profile.pk)
    else:
        form = ProfileForm()  
    context = {"form": form, "action": "Create", "owner": user}
    return render(request, "myapp/profile_form.html", context)
def profile_detail(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    context = {"profile": profile} 
    return render(request, "myapp/profile_detail.html", context)
def profile_update(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile_detail", pk=profile.pk)

    else: 
        form = ProfileForm(instance=profile)
    context = {"form": form, "action": "Update", "owner": profile.user}
    return render(request, "myapp/profile_form.html", context)
def profile_delete(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == "POST":
        profile.delete()
        return redirect("user_list")
    context = {"profile": profile}
    return render(request, "myapp/profile_delete.html", context)