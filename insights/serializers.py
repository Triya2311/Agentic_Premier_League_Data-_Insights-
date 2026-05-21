from rest_framework import serializers
from .models import Insight, TurningPoint, KeyBattle


class InsightSerializer(serializers.ModelSerializer):
    class Meta:
        model = Insight
        fields = [
            'id', 'insight_type', 'content', 'content_expert',
            'content_fantasy', 'over_number', 'generated_at'
        ]


class TurningPointSerializer(serializers.ModelSerializer):
    team_name = serializers.CharField(source='team_affected.short_name', read_only=True)
    team_color = serializers.CharField(source='team_affected.primary_color', read_only=True)

    class Meta:
        model = TurningPoint
        fields = [
            'id', 'over_number', 'event_type', 'description',
            'impact', 'team_name', 'team_color', 'win_prob_change'
        ]


class KeyBattleSerializer(serializers.ModelSerializer):
    batsman_name = serializers.CharField(source='batsman.name', read_only=True)
    batsman_team = serializers.CharField(source='batsman.team.short_name', read_only=True)
    bowler_name = serializers.CharField(source='bowler.name', read_only=True)
    bowler_team = serializers.CharField(source='bowler.team.short_name', read_only=True)

    class Meta:
        model = KeyBattle
        fields = [
            'id', 'batsman_name', 'batsman_team',
            'bowler_name', 'bowler_team', 'context',
            'ai_prediction', 'advantage', 'excitement_score',
            'batsman_stats', 'bowler_stats'
        ]
