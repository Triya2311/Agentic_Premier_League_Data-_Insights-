from django.contrib import admin
from .models import WinProbability, MomentumSnapshot


@admin.register(WinProbability)
class WinProbabilityAdmin(admin.ModelAdmin):
    list_display = ['match', 'over_number', 'team1_probability', 'team2_probability', 'calculated_at']
    list_filter = ['match']
    ordering = ['-calculated_at']


@admin.register(MomentumSnapshot)
class MomentumSnapshotAdmin(admin.ModelAdmin):
    list_display = ['match', 'over_number', 'team1_momentum', 'team2_momentum']
    list_filter = ['match']
