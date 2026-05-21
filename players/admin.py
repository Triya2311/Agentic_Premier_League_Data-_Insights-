from django.contrib import admin
from .models import Player, PlayerStats, PlayerForm, CareerStats


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['name', 'team', 'role', 'jersey_number', 'is_playing_xi', 'nationality']
    list_filter = ['team', 'role', 'is_playing_xi', 'is_overseas']
    search_fields = ['name']
    list_editable = ['is_playing_xi']
    ordering = ['team', 'name']


@admin.register(PlayerStats)
class PlayerStatsAdmin(admin.ModelAdmin):
    list_display = ['player', 'match', 'runs_scored', 'wickets_taken', 'impact_score']
    list_filter = ['match']
    search_fields = ['player__name']


@admin.register(PlayerForm)
class PlayerFormAdmin(admin.ModelAdmin):
    list_display = ['player', 'form_rating', 'avg_impact_score', 'updated_at']
    list_filter = ['form_rating']
    search_fields = ['player__name']


@admin.register(CareerStats)
class CareerStatsAdmin(admin.ModelAdmin):
    list_display = ['player', 'ipl_matches', 'ipl_runs', 'ipl_wickets', 'ipl_strike_rate']
    search_fields = ['player__name']
