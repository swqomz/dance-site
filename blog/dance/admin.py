from django.contrib import admin
from .models import Posts, Likes, Comments, News, AboutUs, Trainer, Auth_sub, UserProfile, Info_sub

# Register your models here.
admin.site.register(Posts)
admin.site.register(Likes)
admin.site.register(Comments)
admin.site.register(News)
admin.site.register(Auth_sub)
admin.site.register(Trainer)
admin.site.register(UserProfile)
admin.site.register(Info_sub)

@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ["phone_number", "email", "address", "updated_at"]

    def has_add_permission(self, request):
        return not AboutUs.objects.exists()