from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'fan_mode', 'favorite_team', 'created_at']
    list_filter = ['fan_mode', 'favorite_team']
    search_fields = ['user__username', 'user__email']
    list_editable = ['fan_mode']
