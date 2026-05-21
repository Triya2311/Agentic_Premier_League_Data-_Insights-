from django.db import models


class FantasyPick(models.Model):
    match = models.ForeignKey('matches.Match', on_delete=models.CASCADE, related_name='fantasy_picks')
    player = models.ForeignKey('players.Player', on_delete=models.CASCADE)
    expected_points = models.FloatField(default=0.0)
    selection_percentage = models.FloatField(default=0.0)
    is_captain_pick = models.BooleanField(default=False)
    is_vc_pick = models.BooleanField(default=False)
    is_differential = models.BooleanField(default=False)
    reason_hinglish = models.TextField(blank=True)
    confidence = models.CharField(
        max_length=10,
        choices=[('high', 'High'), ('medium', 'Medium'), ('low', 'Low')],
        default='medium'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player.name} - Match #{self.match.match_number}"

    class Meta:
        ordering = ['-expected_points']
        unique_together = ['match', 'player']
