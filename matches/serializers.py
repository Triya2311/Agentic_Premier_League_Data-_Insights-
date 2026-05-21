from rest_framework import serializers
from .models import Match, Innings, Over, Ball


class BallSerializer(serializers.ModelSerializer):
    batsman_name = serializers.CharField(source='batsman.name', read_only=True)
    bowler_name = serializers.CharField(source='bowler.name', read_only=True)

    class Meta:
        model = Ball
        fields = [
            'ball_number', 'batsman_name', 'bowler_name',
            'runs', 'is_wicket', 'is_wide', 'is_no_ball',
            'is_four', 'is_six', 'is_dot', 'wicket_type'
        ]


class OverSerializer(serializers.ModelSerializer):
    bowler_name = serializers.CharField(source='bowler.name', read_only=True)
    balls = BallSerializer(many=True, read_only=True)

    class Meta:
        model = Over
        fields = [
            'over_number', 'runs', 'wickets', 'extras',
            'fours', 'sixes', 'bowler_name', 'ai_summary', 'balls'
        ]


class InningsSerializer(serializers.ModelSerializer):
    batting_team_name = serializers.CharField(source='batting_team.short_name', read_only=True)
    current_run_rate = serializers.FloatField(read_only=True)
    required_run_rate = serializers.FloatField(read_only=True)

    class Meta:
        model = Innings
        fields = [
            'innings_number', 'batting_team_name', 'total_runs',
            'wickets', 'overs_completed', 'extras', 'target',
            'current_run_rate', 'required_run_rate', 'is_completed'
        ]


class MatchListSerializer(serializers.ModelSerializer):
    team1_name = serializers.CharField(source='team1.short_name', read_only=True)
    team2_name = serializers.CharField(source='team2.short_name', read_only=True)
    team1_color = serializers.CharField(source='team1.primary_color', read_only=True)
    team2_color = serializers.CharField(source='team2.primary_color', read_only=True)

    class Meta:
        model = Match
        fields = [
            'id', 'match_number', 'team1_name', 'team2_name',
            'team1_color', 'team2_color', 'venue', 'match_date', 'status', 'result'
        ]


class LiveMatchSerializer(serializers.ModelSerializer):
    team1 = serializers.SerializerMethodField()
    team2 = serializers.SerializerMethodField()
    innings_data = serializers.SerializerMethodField()
    toss_info = serializers.SerializerMethodField()

    class Meta:
        model = Match
        fields = [
            'id', 'match_number', 'season', 'venue', 'match_date',
            'status', 'team1', 'team2', 'innings_data', 'toss_info', 'result'
        ]

    def get_team1(self, obj):
        return {
            'id': obj.team1.id,
            'name': obj.team1.name,
            'short_name': obj.team1.short_name,
            'color': obj.team1.primary_color,
        }

    def get_team2(self, obj):
        return {
            'id': obj.team2.id,
            'name': obj.team2.name,
            'short_name': obj.team2.short_name,
            'color': obj.team2.primary_color,
        }

    def get_innings_data(self, obj):
        innings = obj.innings.all().order_by('innings_number')
        return InningsSerializer(innings, many=True).data

    def get_toss_info(self, obj):
        if not obj.toss_winner:
            return None
        return {
            'winner': obj.toss_winner.short_name,
            'decision': obj.toss_decision,
            'summary': f"{obj.toss_winner.short_name} won toss, opted to {obj.toss_decision}"
        }
