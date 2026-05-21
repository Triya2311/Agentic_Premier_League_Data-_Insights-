from rest_framework import serializers
from .models import Team, TeamStats


class TeamSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = Team
        fields = [
            'id', 'name', 'short_name', 'logo_url',
            'primary_color', 'secondary_color', 'home_ground',
            'city', 'titles_won'
        ]

    def get_logo_url(self, obj):
        request = self.context.get('request')
        if obj.logo and request:
            return request.build_absolute_uri(obj.logo.url)
        return None


class TeamStatsSerializer(serializers.ModelSerializer):
    team_name = serializers.CharField(source='team.name', read_only=True)
    team_short = serializers.CharField(source='team.short_name', read_only=True)
    win_percentage = serializers.SerializerMethodField()

    class Meta:
        model = TeamStats
        fields = [
            'id', 'team', 'team_name', 'team_short', 'season',
            'matches_played', 'wins', 'losses', 'nrr', 'points',
            'win_percentage'
        ]

    def get_win_percentage(self, obj):
        if obj.matches_played == 0:
            return 0
        return round((obj.wins / obj.matches_played) * 100, 1)
