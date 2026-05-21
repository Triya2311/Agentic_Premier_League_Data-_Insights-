from django.db import models


class Team(models.Model):
    name = models.CharField(max_length=100)
    short_name = models.CharField(max_length=5)
    logo = models.ImageField(upload_to='teams/', blank=True, null=True)
    primary_color = models.CharField(max_length=7, default='#FFFF00')
    secondary_color = models.CharField(max_length=7, default='#000000')
    home_ground = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=100, blank=True)
    founded_year = models.IntegerField(null=True, blank=True)
    titles_won = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.short_name} - {self.name}"

    class Meta:
        ordering = ['name']


class TeamStats(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='season_stats')
    season = models.IntegerField()
    matches_played = models.IntegerField(default=0)
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    no_results = models.IntegerField(default=0)
    nrr = models.FloatField(default=0.0)
    points = models.IntegerField(default=0)
    highest_score = models.IntegerField(default=0)
    lowest_score = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.team.short_name} - Season {self.season}"

    class Meta:
        unique_together = ['team', 'season']
        ordering = ['-points', '-nrr']
