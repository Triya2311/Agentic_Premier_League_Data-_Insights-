from django.contrib import admin
from .models import Team, TeamStats


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['short_name', 'name', 'city', 'titles_won', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'short_name']
    list_editable = ['is_active']


@admin.register(TeamStats)
class TeamStatsAdmin(admin.ModelAdmin):
    list_display = ['team', 'season', 'matches_played', 'wins', 'losses', 'points', 'nrr']
    list_filter = ['season']
    ordering = ['-points']
