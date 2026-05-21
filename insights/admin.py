from django.contrib import admin
from .models import Insight, TurningPoint, KeyBattle


@admin.register(Insight)
class InsightAdmin(admin.ModelAdmin):
    list_display = ['match', 'insight_type', 'over_number', 'is_ai_generated', 'generated_at']
    list_filter = ['insight_type', 'is_ai_generated']
    search_fields = ['content', 'match__team1__name']
    readonly_fields = ['generated_at']


@admin.register(TurningPoint)
class TurningPointAdmin(admin.ModelAdmin):
    list_display = ['match', 'over_number', 'event_type', 'impact', 'team_affected', 'win_prob_change']
    list_filter = ['event_type', 'impact']


@admin.register(KeyBattle)
class KeyBattleAdmin(admin.ModelAdmin):
    list_display = ['match', 'batsman', 'bowler', 'advantage', 'excitement_score']
    list_filter = ['advantage', 'match']
