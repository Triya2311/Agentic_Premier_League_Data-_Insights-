"""
FanPulse AI — Demo Data Seed Script
Run: python seed_data.py
Populates the database with CSK vs GT match data for hackathon demo.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fanpulse.settings')
django.setup()

from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

from teams.models import Team, TeamStats
from players.models import Player, PlayerForm, CareerStats, PlayerStats
from matches.models import Match, Innings, Over, Ball
from insights.models import TurningPoint, KeyBattle, Insight
from predictions.models import WinProbability, MomentumSnapshot
from accounts.models import UserProfile


print("[CRICKET] FanPulse AI — Seeding demo data...")

# ── Superuser ─────────────────────────────────────────────
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@fanpulse.ai', 'admin123')
    UserProfile.objects.create(user=admin, fan_mode='expert')
    print("[OK] Admin user created: admin / admin123")
else:
    admin = User.objects.get(username='admin')

# ── Demo user ─────────────────────────────────────────────
if not User.objects.filter(username='arjun').exists():
    demo = User.objects.create_user('arjun', 'arjun@fanpulse.ai', 'arjun123')
    UserProfile.objects.create(user=demo, fan_mode='casual')
    print("[OK] Demo user created: arjun / arjun123")

# ── Teams ──────────────────────────────────────────────────
csk, _ = Team.objects.get_or_create(
    short_name='CSK',
    defaults={
        'name': 'Chennai Super Kings',
        'primary_color': '#FFFF00',
        'secondary_color': '#2475C1',
        'home_ground': 'MA Chidambaram Stadium, Chennai',
        'city': 'Chennai',
        'founded_year': 2008,
        'titles_won': 5,
    }
)

gt, _ = Team.objects.get_or_create(
    short_name='GT',
    defaults={
        'name': 'Gujarat Titans',
        'primary_color': '#1C6B9B',
        'secondary_color': '#C8A951',
        'home_ground': 'Narendra Modi Stadium, Ahmedabad',
        'city': 'Ahmedabad',
        'founded_year': 2022,
        'titles_won': 1,
    }
)

# More IPL teams (stub data)
for team_data in [
    ('MI', 'Mumbai Indians', '#004BA0', '#D1AB3E', 'Wankhede Stadium', 'Mumbai', 5),
    ('RCB', 'Royal Challengers Bengaluru', '#EC1C24', '#000000', 'M Chinnaswamy Stadium', 'Bengaluru', 0),
    ('KKR', 'Kolkata Knight Riders', '#3A225D', '#F0D234', 'Eden Gardens', 'Kolkata', 3),
    ('DC', 'Delhi Capitals', '#282968', '#EF1C25', 'Arun Jaitley Stadium', 'Delhi', 0),
    ('PBKS', 'Punjab Kings', '#ED1B24', '#A7A9AC', 'Punjab Cricket Association IS Bindra Stadium', 'Mohali', 0),
    ('RR', 'Rajasthan Royals', '#254AA5', '#FF69B4', 'Sawai Mansingh Stadium', 'Jaipur', 2),
    ('SRH', 'Sunrisers Hyderabad', '#F7A721', '#000000', 'Rajiv Gandhi International Cricket Stadium', 'Hyderabad', 1),
    ('LSG', 'Lucknow Super Giants', '#A4262C', '#ADAFB2', 'BRSABV Ekana Cricket Stadium', 'Lucknow', 0),
]:
    t, _ = Team.objects.get_or_create(
        short_name=team_data[0],
        defaults={
            'name': team_data[1],
            'primary_color': team_data[2],
            'secondary_color': team_data[3],
            'home_ground': team_data[4],
            'city': team_data[5],
            'titles_won': team_data[6],
        }
    )

print("[OK] All teams created")

# ── CSK Players ────────────────────────────────────────────
csk_players = [
    ('Ruturaj Gaikwad', 'BAT', 'RHB', 'NONE', 31, False, 'Indian'),
    ('Devon Conway', 'BAT', 'LHB', 'NONE', 88, True, 'New Zealander'),
    ('Ajinkya Rahane', 'BAT', 'RHB', 'NONE', 27, False, 'Indian'),
    ('Shivam Dube', 'AR', 'LHB', 'RAF', 31, False, 'Indian'),
    ('Ravindra Jadeja', 'AR', 'LHB', 'LAO', 8, False, 'Indian'),
    ('MS Dhoni', 'WK', 'RHB', 'NONE', 7, False, 'Indian'),
    ('Moeen Ali', 'AR', 'LHB', 'RAO', 18, True, 'English'),
    ('Deepak Chahar', 'BOWL', 'RHB', 'RAFM', 90, False, 'Indian'),
    ('Matheesha Pathirana', 'BOWL', 'RHB', 'RAF', 70, True, 'Sri Lankan'),
    ('Tushar Deshpande', 'BOWL', 'RHB', 'RAFM', 63, False, 'Indian'),
    ('Maheesh Theekshana', 'BOWL', 'RHB', 'RAO', 50, True, 'Sri Lankan'),
]

gt_players = [
    ('Shubman Gill', 'BAT', 'RHB', 'NONE', 77, False, 'Indian'),
    ('Wriddhiman Saha', 'WK', 'RHB', 'NONE', 10, False, 'Indian'),
    ('Sai Sudharsan', 'BAT', 'LHB', 'NONE', 28, False, 'Indian'),
    ('Vijay Shankar', 'AR', 'RHB', 'RAFM', 8, False, 'Indian'),
    ('David Miller', 'BAT', 'LHB', 'NONE', 10, True, 'South African'),
    ('Hardik Pandya', 'AR', 'RHB', 'RAFM', 33, False, 'Indian'),
    ('Rashid Khan', 'BOWL', 'RHB', 'RALS', 19, True, 'Afghan'),
    ('Mohammad Shami', 'BOWL', 'RHB', 'RAF', 11, False, 'Indian'),
    ('Alzarri Joseph', 'BOWL', 'RHB', 'RAF', 23, True, 'West Indian'),
    ('Yash Dayal', 'BOWL', 'LHB', 'LAFM', 21, False, 'Indian'),
    ('Noor Ahmad', 'BOWL', 'LHB', 'LAO', 27, True, 'Afghan'),
]

created_csk = []
created_gt = []

for pdata in csk_players:
    p, _ = Player.objects.get_or_create(
        name=pdata[0], team=csk,
        defaults={
            'role': pdata[1], 'batting_style': pdata[2],
            'bowling_style': pdata[3], 'jersey_number': pdata[4],
            'is_overseas': pdata[5], 'nationality': pdata[6],
            'is_playing_xi': True,
        }
    )
    created_csk.append(p)

for pdata in gt_players:
    p, _ = Player.objects.get_or_create(
        name=pdata[0], team=gt,
        defaults={
            'role': pdata[1], 'batting_style': pdata[2],
            'bowling_style': pdata[3], 'jersey_number': pdata[4],
            'is_overseas': pdata[5], 'nationality': pdata[6],
            'is_playing_xi': True,
        }
    )
    created_gt.append(p)

print("[OK] Players created")

# ── Player Form Data ───────────────────────────────────────
form_data = {
    'Ruturaj Gaikwad':  {'scores': [45, 67, 23, 89, 84], 'rating': 'hot', 'impact': 88},
    'Devon Conway':     {'scores': [34, 12, 56, 78, 45], 'rating': 'avg', 'impact': 65},
    'Ravindra Jadeja':  {'scores': [22, 45, 18, 33, 41], 'rating': 'avg', 'impact': 72},
    'MS Dhoni':         {'scores': [28, 15, 44, 31, 19], 'rating': 'avg', 'impact': 68},
    'Matheesha Pathirana': {'scores': [0, 0, 0, 0, 0], 'rating': 'hot', 'impact': 78},
    'Shubman Gill':     {'scores': [88, 23, 112, 45, 67], 'rating': 'hot', 'impact': 91},
    'David Miller':     {'scores': [14, 67, 45, 89, 23], 'rating': 'avg', 'impact': 74},
    'Rashid Khan':      {'scores': [0, 0, 0, 0, 0], 'rating': 'hot', 'impact': 85},
    'Mohammad Shami':   {'scores': [0, 0, 0, 0, 0], 'rating': 'hot', 'impact': 80},
}

all_players = Player.objects.filter(team__in=[csk, gt])
for player in all_players:
    fd = form_data.get(player.name, {'scores': [25, 30, 20, 35, 28], 'rating': 'avg', 'impact': 50})
    PlayerForm.objects.get_or_create(
        player=player,
        defaults={
            'last_5_scores': fd['scores'],
            'last_5_fantasy_points': [s * 0.8 + 10 for s in fd['scores']],
            'form_rating': fd['rating'],
            'avg_impact_score': fd['impact'],
        }
    )

    CareerStats.objects.get_or_create(
        player=player,
        defaults={
            'ipl_matches': 80,
            'ipl_runs': 2400 if player.role in ('BAT', 'WK', 'AR') else 200,
            'ipl_average': 35.0 if player.role in ('BAT', 'WK') else 20.0,
            'ipl_strike_rate': 145.0 if player.role in ('BAT', 'WK', 'AR') else 110.0,
            'ipl_fifties': 18,
            'ipl_wickets': 80 if player.role in ('BOWL', 'AR') else 5,
            'ipl_economy': 7.8 if player.role in ('BOWL', 'AR') else 9.0,
            'powerplay_sr': 142.0,
            'middle_overs_sr': 128.0,
            'death_overs_sr': 175.0,
            'vs_spin_avg': 38.0,
            'vs_pace_avg': 44.0,
        }
    )

print("[OK] Player form & career stats created")

# ── Match ──────────────────────────────────────────────────
match_date = timezone.now() - timedelta(hours=1)
match, _ = Match.objects.get_or_create(
    match_number=14,
    defaults={
        'team1': csk,
        'team2': gt,
        'venue': 'Narendra Modi Stadium, Ahmedabad',
        'match_date': match_date,
        'season': 2025,
        'status': 'live',
        'toss_winner': csk,
        'toss_decision': 'bowl',
    }
)

# ── Innings ─────────────────────────────────────────────────
inn1, _ = Innings.objects.get_or_create(
    match=match, innings_number=1,
    defaults={
        'batting_team': gt,
        'total_runs': 172,
        'wickets': 8,
        'overs_completed': 20.0,
        'extras': 14,
        'is_completed': True,
    }
)

inn2, _ = Innings.objects.get_or_create(
    match=match, innings_number=2,
    defaults={
        'batting_team': csk,
        'total_runs': 124,
        'wickets': 3,
        'overs_completed': 14.2,
        'target': 173,
        'extras': 6,
        'is_completed': False,
    }
)

print("[OK] Match & innings created")

# ── Overs (last few of 2nd innings) ────────────────────────
ruturaj = Player.objects.get(name='Ruturaj Gaikwad', team=csk)
rashid = Player.objects.get(name='Rashid Khan', team=gt)
shami = Player.objects.get(name='Mohammad Shami', team=gt)

overs_data = [
    (10, 6, 0, shami),
    (11, 8, 1, rashid),
    (12, 10, 0, shami),
    (13, 12, 0, rashid),
    (14, 14, 0, shami),
]

for over_num, runs, wkts, bowler in overs_data:
    over, _ = Over.objects.get_or_create(
        innings=inn2, over_number=over_num,
        defaults={
            'runs': runs, 'wickets': wkts,
            'fours': runs // 5, 'sixes': runs // 8,
            'bowler': bowler,
            'ai_summary': f"Over {over_num}: {runs} runs, {wkts} wickets — {'Wicket!' if wkts else 'Good batting!'}",
        }
    )

print("[OK] Over data created")

# ── Player Stats for this match ─────────────────────────────
bat_stats = [
    (ruturaj, 84, 52, 8, 4, 161.5, False),
    (Player.objects.get(name='MS Dhoni', team=csk), 18, 14, 1, 1, 128.6, False),
]

for player, runs, balls, fours, sixes, sr, not_out in bat_stats:
    ps, _ = PlayerStats.objects.get_or_create(
        player=player, match=match,
        defaults={
            'runs_scored': runs, 'balls_faced': balls,
            'fours': fours, 'sixes': sixes,
            'strike_rate': sr, 'is_not_out': not_out,
            'impact_score': min(100, runs * 0.4 + (sr - 120) / 80 * 20 + fours * 2 + sixes * 3),
        }
    )

bowl_stats = [
    (rashid, 2, 3.0, 24, 8.0, 0),
    (shami, 1, 3.2, 22, 6.6, 1),
]
for player, wkts, overs, runs_con, eco, maidens in bowl_stats:
    ps, _ = PlayerStats.objects.get_or_create(
        player=player, match=match,
        defaults={
            'wickets_taken': wkts, 'overs_bowled': overs,
            'runs_conceded': runs_con, 'economy': eco,
            'maidens': maidens,
            'impact_score': wkts * 14 + max(0, (9 - eco) * 4),
        }
    )

print("[OK] Player match stats created")

# ── Turning Points ─────────────────────────────────────────
tp_data = [
    (2.4, 'wicket', 'Shubman Gill out for 12! GT top order collapsed early.', 'negative', gt, -18.5),
    (8.1, 'partnership', 'Miller-Shankar 45-run stand — GT stabilizing!', 'positive', gt, 12.0),
    (13.5, 'wicket', 'Ruturaj Gaikwad hit first boundary — CSK chase on track!', 'positive', csk, 8.0),
    (11.3, 'six', 'Ruturaj hit back-to-back sixes off Rashid!', 'positive', csk, 15.0),
]

for over, evt, desc, imp, team, change in tp_data:
    TurningPoint.objects.get_or_create(
        match=match, over_number=over,
        defaults={
            'event_type': evt, 'description': desc,
            'impact': imp, 'team_affected': team,
            'win_prob_change': change,
        }
    )

print("[OK] Turning points created")

# ── Key Battles ────────────────────────────────────────────
try:
    shubman = Player.objects.get(name='Shubman Gill', team=gt)
    pathirana = Player.objects.get(name='Matheesha Pathirana', team=csk)

    KeyBattle.objects.get_or_create(
        match=match, batsman=ruturaj, bowler=rashid,
        defaults={
            'context': 'Ruturaj vs Rashid in Middle Overs',
            'ai_prediction': 'Rashid ne pehle bhi Ruturaj ko pareshaan kiya hai! Lekin aaj Ruturaj itna set hai ki koi bhi rok nahi sakta. Edge-of-seat battle hogi!',
            'advantage': 'batsman',
            'excitement_score': 92,
            'batsman_stats': {'vs_spin_avg': 45.2, 'recent_sr': 161.5},
            'bowler_stats': {'economy': 8.0, 'wickets_this_match': 2},
        }
    )
    KeyBattle.objects.get_or_create(
        match=match, batsman=shubman, bowler=pathirana,
        defaults={
            'context': 'Shubman vs Pathirana in Powerplay',
            'ai_prediction': 'Pathirana ki toe-crushing yorker aur Shubman ki cover drive — aaj ka highlight hoga! Match-defining moment aa sakta hai!',
            'advantage': 'balanced',
            'excitement_score': 85,
            'batsman_stats': {'avg': 45.0, 'powerplay_sr': 142.0},
            'bowler_stats': {'economy': 7.2, 'wickets': 1},
        }
    )
except Player.DoesNotExist:
    pass

print("[OK] Key battles created")

# ── Win Probability History ─────────────────────────────────
wp_history = [
    (0, 50, 50), (2, 42, 58), (5, 38, 62), (8, 45, 55),
    (10, 52, 48), (12, 61, 39), (14, 68, 32),
]
for over, csk_prob, gt_prob in wp_history:
    WinProbability.objects.get_or_create(
        match=match, over_number=float(over),
        defaults={
            'team1_probability': csk_prob,
            'team2_probability': gt_prob,
        }
    )

print("[OK] Win probability history created")

# ── AI Insights ─────────────────────────────────────────────
Insight.objects.get_or_create(
    match=match, insight_type='narrator', over_number=14.2,
    defaults={
        'content': 'Ruturaj Gaikwad ne phir se CSK ko sambhal liya! Last 3 overs me 34 runs aur GT ke bowlers bilkul helpless lag rahe hain. Kya Dhoni bhi aaj finisher ka role nibhayenge?',
        'content_expert': 'CSK requires 49 runs from 34 balls with 7 wickets in hand. Gaikwad\'s strike rate of 161.5 ensures the asking rate remains manageable. Rashid\'s economy has climbed to 8.0 after the 11th over — a key data point.',
        'content_fantasy': 'Fantasy tip: Ruturaj ke 84 runs me 70+ points already! Century possible — captain choice confirm!',
    }
)

print("[OK] Insights created")
print()
print("=" * 50)
print("[DONE] FanPulse AI demo data seeded successfully!")
print("=" * 50)
print()
print("📌 Admin Panel: http://127.0.0.1:8000/admin/")
print("   Username: admin | Password: admin123")
print()
print("[CRICKET] Live Dashboard: http://127.0.0.1:8000/match/14/live/")
print("🤖 API Test: http://127.0.0.1:8000/api/match/live/?match=14")
print("📊 Win Prob: http://127.0.0.1:8000/api/prediction/win-probability/?match=14")
print()
print("Match: CSK vs GT | Match #14 | Ahmedabad | Status: LIVE")
