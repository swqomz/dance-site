from django.urls import path
from dance import views


urlpatterns = [
    path("", views.homepage, name="homepage"),
    path("trainers/", views.trainers_page, name="trainers_page"),
    path("news/", views.news_page, name="news_page"),
    path("contacts/", views.contacts, name="contacts"),
    path("signup/", views.signup_view, name="signup"),
    path("author/<int:author_id>/", views.author_profile, name="author_profile"),
    path("author/<int:author_id>/toggle/", views.toggle_subscription, name="toggle_subscription"),
    path("post/<int:post_id>/like/", views.toggle_like, name="toggle_like"),
]