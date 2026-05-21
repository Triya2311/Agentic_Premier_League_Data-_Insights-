from rest_framework import serializers
from .models import WinProbability, MomentumSnapshot


class WinProbabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = WinProbability
        fields = ['over_number', 'team1_probability', 'team2_probability', 'calculated_at']


class MomentumSnapshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = MomentumSnapshot
        fields = ['over_number', 'team1_momentum', 'team2_momentum', 'pressure_bat', 'pressure_bowl']
