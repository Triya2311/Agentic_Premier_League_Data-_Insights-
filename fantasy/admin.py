from django.contrib import admin
from .models import FantasyPick


@admin.register(FantasyPick)
class FantasyPickAdmin(admin.ModelAdmin):
    list_display = [
        'player', 'match', 'expected_points',
        'is_captain_pick', 'is_vc_pick', 'is_differential', 'confidence'
    ]
    list_filter = ['is_captain_pick', 'is_differential', 'confidence']
    search_fields = ['player__name']
    ordering = ['-expected_points']
