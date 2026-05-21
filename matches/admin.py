from django.contrib import admin
from .models import Match, Innings, Over, Ball


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = [
        'match_number', 'team1', 'team2', 'venue',
        'match_date', 'status', 'season'
    ]
    list_filter = ['status', 'season']
    search_fields = ['team1__name', 'team2__name', 'venue']
    list_editable = ['status']
    ordering = ['-match_date']
    actions = ['mark_as_live', 'mark_as_completed']

    def mark_as_live(self, request, queryset):
        queryset.update(status='live')
        self.message_user(request, 'Selected matches marked as LIVE!')

    def mark_as_completed(self, request, queryset):
        queryset.update(status='completed')
        self.message_user(request, 'Selected matches marked as COMPLETED!')

    mark_as_live.short_description = 'Mark as LIVE'
    mark_as_completed.short_description = 'Mark as COMPLETED'


@admin.register(Innings)
class InningsAdmin(admin.ModelAdmin):
    list_display = [
        'match', 'innings_number', 'batting_team',
        'total_runs', 'wickets', 'overs_completed'
    ]
    list_filter = ['match']


@admin.register(Over)
class OverAdmin(admin.ModelAdmin):
    list_display = ['innings', 'over_number', 'runs', 'wickets', 'bowler']
    list_filter = ['innings__match']


@admin.register(Ball)
class BallAdmin(admin.ModelAdmin):
    list_display = [
        'over', 'ball_number', 'batsman', 'bowler',
        'runs', 'is_wicket', 'is_four', 'is_six'
    ]
    list_filter = ['is_wicket', 'is_four', 'is_six']
