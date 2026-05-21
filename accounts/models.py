from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    FAN_MODES = [
        ('casual', 'Casual'),
        ('expert', 'Expert'),
        ('fantasy', 'Fantasy'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    fan_mode = models.CharField(max_length=10, choices=FAN_MODES, default='casual')
    favorite_team = models.ForeignKey(
        'teams.Team', null=True, blank=True, on_delete=models.SET_NULL
    )
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} ({self.fan_mode})"

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
