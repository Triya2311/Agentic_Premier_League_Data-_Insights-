from django.db import models


class Match(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('live', 'Live'),
        ('completed', 'Completed'),
        ('abandoned', 'Abandoned'),
    ]

    team1 = models.ForeignKey(
        'teams.Team', related_name='home_matches', on_delete=models.CASCADE
    )
    team2 = models.ForeignKey(
        'teams.Team', related_name='away_matches', on_delete=models.CASCADE
    )
    venue = models.CharField(max_length=200)
    match_date = models.DateTimeField()
    match_number = models.IntegerField()
    season = models.IntegerField(default=2025)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='upcoming')
    toss_winner = models.ForeignKey(
        'teams.Team', null=True, blank=True,
        related_name='toss_wins', on_delete=models.SET_NULL
    )
    toss_decision = models.CharField(
        max_length=4, choices=[('bat', 'Bat'), ('bowl', 'Bowl')], null=True, blank=True
    )
    result = models.TextField(blank=True)
    winner = models.ForeignKey(
        'teams.Team', null=True, blank=True,
        related_name='won_matches', on_delete=models.SET_NULL
    )
    external_match_id = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"Match #{self.match_number}: {self.team1.short_name} vs {self.team2.short_name}"

    class Meta:
        ordering = ['-match_date']
        verbose_name_plural = 'Matches'

    @property
    def title(self):
        return f"{self.team1.short_name} vs {self.team2.short_name}"


class Innings(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='innings')
    batting_team = models.ForeignKey('teams.Team', on_delete=models.CASCADE)
    innings_number = models.IntegerField()
    total_runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)
    overs_completed = models.FloatField(default=0.0)
    extras = models.IntegerField(default=0)
    target = models.IntegerField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Innings {self.innings_number} - {self.batting_team.short_name}"

    @property
    def current_run_rate(self):
        if self.overs_completed == 0:
            return 0
        return round(self.total_runs / self.overs_completed, 2)

    @property
    def required_run_rate(self):
        if not self.target or self.overs_completed >= 20:
            return 0
        runs_needed = self.target - self.total_runs
        balls_left = (20 - self.overs_completed) * 6
        if balls_left <= 0:
            return 99.99
        return round((runs_needed / balls_left) * 6, 2)

    class Meta:
        unique_together = ['match', 'innings_number']


class Over(models.Model):
    innings = models.ForeignKey(Innings, on_delete=models.CASCADE, related_name='overs')
    over_number = models.IntegerField()
    runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)
    extras = models.IntegerField(default=0)
    fours = models.IntegerField(default=0)
    sixes = models.IntegerField(default=0)
    bowler = models.ForeignKey(
        'players.Player', on_delete=models.SET_NULL, null=True, related_name='overs_bowled'
    )
    ai_summary = models.TextField(blank=True)

    def __str__(self):
        return f"Over {self.over_number} - {self.innings}"

    class Meta:
        ordering = ['over_number']
        unique_together = ['innings', 'over_number']


class Ball(models.Model):
    WICKET_TYPES = [
        ('bowled', 'Bowled'), ('caught', 'Caught'), ('lbw', 'LBW'),
        ('run_out', 'Run Out'), ('stumped', 'Stumped'),
        ('hit_wicket', 'Hit Wicket'), ('obstructing', 'Obstructing Field'),
    ]

    over = models.ForeignKey(Over, on_delete=models.CASCADE, related_name='balls')
    ball_number = models.IntegerField()
    batsman = models.ForeignKey(
        'players.Player', related_name='balls_faced_set', on_delete=models.CASCADE
    )
    bowler = models.ForeignKey(
        'players.Player', related_name='balls_bowled_set', on_delete=models.CASCADE
    )
    runs = models.IntegerField(default=0)
    is_wicket = models.BooleanField(default=False)
    is_wide = models.BooleanField(default=False)
    is_no_ball = models.BooleanField(default=False)
    is_four = models.BooleanField(default=False)
    is_six = models.BooleanField(default=False)
    is_dot = models.BooleanField(default=False)
    wicket_type = models.CharField(max_length=15, choices=WICKET_TYPES, blank=True)
    dismissed_player = models.ForeignKey(
        'players.Player', related_name='dismissals',
        null=True, blank=True, on_delete=models.SET_NULL
    )

    def __str__(self):
        return f"Ball {self.over.over_number}.{self.ball_number}"

    class Meta:
        ordering = ['over__over_number', 'ball_number']
