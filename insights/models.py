from django.db import models


class Insight(models.Model):
    INSIGHT_TYPES = [
        ('narrator', 'Match Narrator'),
        ('over_summary', 'Over Summary'),
        ('key_battle', 'Key Battle'),
        ('final_summary', 'Final Summary'),
        ('player_spotlight', 'Player Spotlight'),
    ]

    match = models.ForeignKey('matches.Match', on_delete=models.CASCADE, related_name='insights')
    insight_type = models.CharField(max_length=20, choices=INSIGHT_TYPES)
    content = models.TextField()
    content_expert = models.TextField(blank=True)
    content_fantasy = models.TextField(blank=True)
    over_number = models.FloatField(null=True, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)
    is_ai_generated = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.insight_type} - Match #{self.match.match_number} Over {self.over_number}"

    class Meta:
        ordering = ['-generated_at']


class TurningPoint(models.Model):
    EVENTS = [
        ('wicket', 'Wicket'),
        ('six', 'Six'),
        ('four', 'Four'),
        ('partnership', 'Big Partnership'),
        ('maiden', 'Maiden Over'),
        ('super_over', 'Super Over'),
    ]
    IMPACT = [('positive', 'Positive'), ('negative', 'Negative')]

    match = models.ForeignKey('matches.Match', on_delete=models.CASCADE, related_name='turning_points')
    over_number = models.FloatField()
    event_type = models.CharField(max_length=20, choices=EVENTS)
    description = models.TextField()
    impact = models.CharField(max_length=10, choices=IMPACT)
    team_affected = models.ForeignKey('teams.Team', on_delete=models.CASCADE)
    win_prob_change = models.FloatField(default=0.0)

    def __str__(self):
        return f"Turn at {self.over_number} - {self.event_type}"

    class Meta:
        ordering = ['over_number']


class KeyBattle(models.Model):
    match = models.ForeignKey('matches.Match', on_delete=models.CASCADE, related_name='key_battles')
    batsman = models.ForeignKey('players.Player', related_name='battles_as_bat', on_delete=models.CASCADE)
    bowler = models.ForeignKey('players.Player', related_name='battles_as_bowl', on_delete=models.CASCADE)
    context = models.CharField(max_length=200)
    ai_prediction = models.TextField(blank=True)
    advantage = models.CharField(
        max_length=10,
        choices=[('batsman', 'Batsman'), ('bowler', 'Bowler'), ('balanced', 'Balanced')],
        default='balanced'
    )
    excitement_score = models.IntegerField(default=70)
    batsman_stats = models.JSONField(default=dict)
    bowler_stats = models.JSONField(default=dict)

    def __str__(self):
        return f"{self.batsman.name} vs {self.bowler.name}"

    class Meta:
        ordering = ['-excitement_score']
