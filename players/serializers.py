from rest_framework import serializers
from .models import Player, PlayerStats, PlayerForm, CareerStats


class PlayerFormSerializer(serializers.ModelSerializer):
    trend = serializers.SerializerMethodField()

    class Meta:
        model = PlayerForm
        fields = [
            'form_rating', 'last_5_scores', 'last_5_wickets',
            'avg_impact_score', 'trend', 'updated_at'
        ]

    def get_trend(self, obj):
        scores = obj.last_5_scores
        if len(scores) < 2:
            return 'stable'
        recent = sum(scores[-2:]) / 2
        older = sum(scores[:3]) / max(len(scores[:3]), 1)
        if recent > older * 1.2:
            return 'rising'
        elif recent < older * 0.8:
            return 'falling'
        return 'stable'


class CareerStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerStats
        fields = '__all__'
        read_only_fields = ['player']


class PlayerStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlayerStats
        fields = '__all__'


class PlayerListSerializer(serializers.ModelSerializer):
    team_name = serializers.CharField(source='team.short_name', read_only=True)
    team_color = serializers.CharField(source='team.primary_color', read_only=True)
    photo_url = serializers.SerializerMethodField()
    form_rating = serializers.SerializerMethodField()
    impact_score = serializers.SerializerMethodField()

    class Meta:
        model = Player
        fields = [
            'id', 'name', 'team_name', 'team_color', 'role',
            'photo_url', 'jersey_number', 'is_playing_xi',
            'form_rating', 'impact_score'
        ]

    def get_photo_url(self, obj):
        request = self.context.get('request')
        if obj.photo and request:
            return request.build_absolute_uri(obj.photo.url)
        return f"/static/images/player_default.png"

    def get_form_rating(self, obj):
        try:
            return obj.form.form_rating
        except PlayerForm.DoesNotExist:
            return 'avg'

    def get_impact_score(self, obj):
        try:
            return obj.form.avg_impact_score
        except PlayerForm.DoesNotExist:
            return 0.0


class PlayerSmartCardSerializer(serializers.ModelSerializer):
    team_name = serializers.CharField(source='team.short_name', read_only=True)
    team_full_name = serializers.CharField(source='team.name', read_only=True)
    team_color = serializers.CharField(source='team.primary_color', read_only=True)
    photo_url = serializers.SerializerMethodField()
    form = PlayerFormSerializer(read_only=True)
    career = CareerStatsSerializer(read_only=True)
    role_display = serializers.CharField(source='get_role_display', read_only=True)

    class Meta:
        model = Player
        fields = [
            'id', 'name', 'team_name', 'team_full_name', 'team_color',
            'role', 'role_display', 'batting_style', 'bowling_style',
            'nationality', 'age', 'photo_url', 'jersey_number',
            'is_playing_xi', 'is_overseas', 'form', 'career'
        ]

    def get_photo_url(self, obj):
        request = self.context.get('request')
        if obj.photo and request:
            return request.build_absolute_uri(obj.photo.url)
        return '/static/images/player_default.png'
