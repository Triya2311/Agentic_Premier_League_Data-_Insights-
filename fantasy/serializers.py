from rest_framework import serializers
from .models import FantasyPick


class FantasyPickSerializer(serializers.ModelSerializer):
    player_name = serializers.CharField(source='player.name', read_only=True)
    team = serializers.CharField(source='player.team.short_name', read_only=True)
    role = serializers.CharField(source='player.get_role_display', read_only=True)

    class Meta:
        model = FantasyPick
        fields = [
            'id', 'player_name', 'team', 'role',
            'expected_points', 'selection_percentage',
            'is_captain_pick', 'is_vc_pick', 'is_differential',
            'reason_hinglish', 'confidence'
        ]
