from django.db import models


class WinProbability(models.Model):
    match = models.ForeignKey('matches.Match', on_delete=models.CASCADE, related_name='win_probabilities')
    over_number = models.FloatField()
    team1_probability = models.FloatField()
    team2_probability = models.FloatField()
    calculated_at = models.DateTimeField(auto_now_add=True)
    factors = models.JSONField(default=dict)

    def __str__(self):
        return f"Win Prob - Match #{self.match.match_number} Over {self.over_number}"

    class Meta:
        ordering = ['over_number']


class MomentumSnapshot(models.Model):
    match = models.ForeignKey('matches.Match', on_delete=models.CASCADE, related_name='momentum_snapshots')
    over_number = models.FloatField()
    team1_momentum = models.FloatField(default=50)
    team2_momentum = models.FloatField(default=50)
    pressure_bat = models.FloatField(default=0)
    pressure_bowl = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Momentum - Match #{self.match.match_number} Over {self.over_number}"

    class Meta:
        ordering = ['over_number']
