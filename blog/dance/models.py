from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    username = models.CharField(max_length=20, unique=True)
    last_name = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return self.username
    
class Posts(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    title = models.CharField(max_length=250)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    cover = models.ImageField(upload_to="post_covers/", blank=True, null=True)
    published_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
    def likes_count(self):
        return self.likes.count()
    
    def comments_count(self):
        return self.comment.count()

class Likes(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="liked_posts")
    post = models.ForeignKey(Posts, on_delete=models.CASCADE, related_name="likes")
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "post")

class Comments(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    post = models.ForeignKey(Posts, on_delete=models.CASCADE, related_name="comments")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class News(models.Model):
    title = models.CharField(max_length=255)              # заголовок новини
    content = models.TextField()                          # текст новини
    cover = models.ImageField(upload_to="news_covers/",blank=True, null=True) #обкладинка
    is_featured = models.BooleanField(default=False)      # чи показувати на головній
    created_at = models.DateTimeField(auto_now_add=True)  # дата створення
    updated_at = models.DateTimeField(auto_now=True)      # дата оновлення

    def __str__(self):
        return self.title

class Trainer(models.Model):
    name = models.CharField(max_length=100)                     # ім'я тренера
    photo = models.ImageField(upload_to="trainers/", blank=True, null=True)  # фото
    phone_number = models.CharField(max_length=20, blank=True)  # телефон
    experience = models.TextField()                             # досвід роботи
    hobbies = models.TextField(blank=True)                      # захоплення
    motto = models.CharField(max_length=255, blank=True)        # гасло
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Info_sub(models.Model):
    email = models.EmailField(unique=True)          # електронна адреса
    is_active = models.BooleanField(default=True)   # чи є підписка
    sub_at = models.DateTimeField(auto_now_add=True) # дата підписки
    unsub_at = models.DateTimeField(blank=True, null=True) # дата відписки

    def __str__(self):
        return f"Info_sub: {self.email}"

    def unsub(self):
        self.is_active = False
        from django.utils import timezone
        self.unsub_at = timezone.now()
        self.save()
        
class AboutUs(models.Model):
    phone_number = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=255, blank=True)
    text = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "About Us"

    class Meta:
        verbose_name_plural = "About Us"


class Auth_sub(models.Model):
    subscriber = models.ForeignKey(User, on_delete=models.CASCADE, related_name="subscriptions")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="followers")
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ("subscriber", "author")

    def __str__(self):
        return f"{self.subscriber.username} -> {self.author.username}"
    
    def unsubscribe(self):
        self.is_active = False
        self.save()

    def __str__(self):
        return f"About Us - {self.email}"