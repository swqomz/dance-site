from django.shortcuts import get_object_or_404, redirect, render
from django.http import JsonResponse
from .models import Posts, Likes, News, AboutUs, Trainer, Auth_sub
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate


def toggle_like(request, post_id):
    post = get_object_or_404(Posts, id=post_id)
    like, created = Likes.objects.get_or_create(user=request.user, post=post)

    if not created:
        like.delete()
        return JsonResponse({"status": "unliked", "likes_count": post.likes.count()})

    return JsonResponse({"status": "liked", "likes_count": post.likes.count()})


def homepage(request):
    banners = News.objects.filter(is_featured=True).order_by("-created_at")[:5]
    posts = Posts.objects.all().order_by("-created_at")
    return render(request, "dance/homepage.html", {"banners": banners, "posts": posts})


def trainers_page(request):
    trainers = Trainer.objects.all()
    return render(request, "dance/trainers.html", {"trainers": trainers})


def toggle_subscription(request, author_id):
    author = get_object_or_404(User, id=author_id)

    sub, created = Auth_sub.objects.get_or_create(
        subscriber=request.user, author=author
    )

    if not created:
        if sub.is_active:
            sub.unsubscribe()
            return JsonResponse({"status": "unsubscribed"})
        else:
            sub.is_active = True
            sub.save()
            return JsonResponse({"status": "resubscribed"})
    else:
        return JsonResponse({"status": "subscribed"})


def author_profile(request, author_id):
    author = get_object_or_404(User, id=author_id)
    subscription = Auth_sub.objects.filter(
        subscriber=request.user, author=author, is_active=True
    ).first()

    return render(request, "dance/author_profile.html", {"author": author, "is_subscribed": bool(subscription)})


def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("homepage")
    else:
        form = UserCreationForm()
    return render(request, "dance/auth.html", {"form": form})


def contacts(request):
    about = AboutUs.objects.first()
    return render(request, "dance/contacts.html", {"about": about})


def news_page(request):
    news = News.objects.all().order_by("-created_at")
    return render(request, "dance/news.html", {"news": news})