from django.db import models


class Player(models.Model):
    ROLE_CHOICES = [
        ('BAT', 'Batsman'),
        ('BOWL', 'Bowler'),
        ('AR', 'All Rounder'),
        ('WK', 'Wicket Keeper'),
    ]
    BATTING_STYLE = [
        ('RHB', 'Right Hand Bat'),
        ('LHB', 'Left Hand Bat'),
    ]
    BOWLING_STYLE = [
        ('RAF', 'Right Arm Fast'),
        ('LAF', 'Left Arm Fast'),
        ('RAFM', 'Right Arm Fast Medium'),
        ('LAFM', 'Left Arm Fast Medium'),
        ('RAO', 'Right Arm Off Spin'),
        ('RALS', 'Right Arm Leg Spin'),
        ('LAO', 'Left Arm Orthodox'),
        ('NONE', 'Does not bowl'),
    ]

    name = models.CharField(max_length=100)
    team = models.ForeignKey('teams.Team', on_delete=models.CASCADE, related_name='players')
    role = models.CharField(max_length=4, choices=ROLE_CHOICES)
    batting_style = models.CharField(max_length=4, choices=BATTING_STYLE, default='RHB')
    bowling_style = models.CharField(max_length=5, choices=BOWLING_STYLE, default='NONE')
    nationality = models.CharField(max_length=50, default='Indian')
    age = models.IntegerField(null=True, blank=True)
    photo = models.ImageField(upload_to='players/', blank=True, null=True)
    jersey_number = models.IntegerField(null=True, blank=True)
    is_playing_xi = models.BooleanField(default=False)
    is_overseas = models.BooleanField(default=False)
    base_price = models.FloatField(default=0.0)
    sold_price = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.name} ({self.team.short_name})"

    class Meta:
        ordering = ['name']


class PlayerStats(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='match_stats')
    match = models.ForeignKey('matches.Match', on_delete=models.CASCADE, related_name='player_stats')

    # Batting
    runs_scored = models.IntegerField(default=0)
    balls_faced = models.IntegerField(default=0)
    fours = models.IntegerField(default=0)
    sixes = models.IntegerField(default=0)
    strike_rate = models.FloatField(default=0.0)
    is_not_out = models.BooleanField(default=False)
    dismissal_type = models.CharField(max_length=30, blank=True)

    # Bowling
    wickets_taken = models.IntegerField(default=0)
    overs_bowled = models.FloatField(default=0.0)
    runs_conceded = models.IntegerField(default=0)
    economy = models.FloatField(default=0.0)
    maidens = models.IntegerField(default=0)
    dot_balls = models.IntegerField(default=0)

    # Fielding
    catches = models.IntegerField(default=0)
    run_outs = models.IntegerField(default=0)
    stumpings = models.IntegerField(default=0)

    # Impact
    impact_score = models.FloatField(default=0.0)
    fantasy_points = models.FloatField(default=0.0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player.name} in Match #{self.match.match_number}"

    class Meta:
        unique_together = ['player', 'match']


class PlayerForm(models.Model):
    FORM_CHOICES = [
        ('hot', 'In Form'),
        ('avg', 'Average'),
        ('cold', 'Out of Form'),
    ]

    player = models.OneToOneField(Player, on_delete=models.CASCADE, related_name='form')
    last_5_scores = models.JSONField(default=list)
    last_5_wickets = models.JSONField(default=list)
    last_5_economy = models.JSONField(default=list)
    last_5_fantasy_points = models.JSONField(default=list)
    form_rating = models.CharField(max_length=4, choices=FORM_CHOICES, default='avg')
    avg_impact_score = models.FloatField(default=0.0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.player.name} - {self.form_rating}"


class CareerStats(models.Model):
    player = models.OneToOneField(Player, on_delete=models.CASCADE, related_name='career')

    # IPL Career Batting
    ipl_matches = models.IntegerField(default=0)
    ipl_runs = models.IntegerField(default=0)
    ipl_average = models.FloatField(default=0.0)
    ipl_strike_rate = models.FloatField(default=0.0)
    ipl_fifties = models.IntegerField(default=0)
    ipl_hundreds = models.IntegerField(default=0)
    ipl_highest_score = models.IntegerField(default=0)

    # IPL Career Bowling
    ipl_wickets = models.IntegerField(default=0)
    ipl_bowling_average = models.FloatField(default=0.0)
    ipl_economy = models.FloatField(default=0.0)
    ipl_best_bowling = models.CharField(max_length=10, blank=True)

    # Phase stats
    powerplay_sr = models.FloatField(default=0.0)
    middle_overs_sr = models.FloatField(default=0.0)
    death_overs_sr = models.FloatField(default=0.0)

    # vs types
    vs_spin_avg = models.FloatField(default=0.0)
    vs_pace_avg = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.player.name} Career Stats"
