from players.models import Player, PlayerForm, PlayerStats
from matches.models import Match


class FantasyAssistantService:
    """
    AI-powered fantasy team suggestions engine.
    """

    POINTS_SYSTEM = {
        'run': 1,
        'four': 1,
        'six': 2,
        'fifty_bonus': 8,
        'hundred_bonus': 16,
        'duck_penalty': -2,
        'wicket': 25,
        'lbw_bowled_bonus': 8,
        'maiden': 12,
        'economy_bonus_5': 6,
        'economy_bonus_6': 4,
        'economy_penalty_10': -2,
        'economy_penalty_11': -4,
        'catch': 8,
        'stumping': 12,
        'run_out': 6,
        'captain_multiplier': 2,
        'vc_multiplier': 1.5,
    }

    def get_suggestions(self, match_id: int) -> dict:
        try:
            match = Match.objects.get(pk=match_id)
        except Match.DoesNotExist:
            return {'error': 'Match not found'}

        team1_players = Player.objects.filter(team=match.team1, is_playing_xi=True)
        team2_players = Player.objects.filter(team=match.team2, is_playing_xi=True)
        all_players = list(team1_players) + list(team2_players)

        scored = []
        for player in all_players:
            pick_data = self._score_player(player, match)
            scored.append(pick_data)

        scored.sort(key=lambda x: x['expected_points'], reverse=True)

        # Build valid XI (max 7 from one team, role constraints)
        xi = self._build_xi(scored, match)

        # Captain and VC
        captain = xi[0] if xi else None
        vc = xi[1] if len(xi) > 1 else None

        differentials = [p for p in scored if p['is_differential']][:3]
        avoid = scored[-3:]

        return {
            'match_id': match_id,
            'playing_xi': xi[:11],
            'captain': captain,
            'vice_captain': vc,
            'differentials': differentials,
            'avoid_list': [p['name'] for p in avoid],
            'all_picks': scored,
            'tip': self._generate_tip(xi, match),
        }

    def _score_player(self, player: Player, match: Match) -> dict:
        base_points = self._base_points(player)

        try:
            form = player.form
            form_multiplier = {'hot': 1.30, 'avg': 1.00, 'cold': 0.70}[form.form_rating]
            last_pts = form.last_5_fantasy_points
            avg_recent = sum(last_pts) / len(last_pts) if last_pts else base_points
        except PlayerForm.DoesNotExist:
            form_multiplier = 1.0
            avg_recent = base_points
            form = None

        expected = round((avg_recent * 0.6 + base_points * 0.4) * form_multiplier, 1)
        selection_pct = round(min(90, max(5, expected * 0.7 + (20 if player.role == 'AR' else 0))), 1)

        reason = self._reason(player, form, expected)

        return {
            'player_id': player.id,
            'name': player.name,
            'team': player.team.short_name,
            'role': player.get_role_display(),
            'expected_points': expected,
            'selection_percentage': selection_pct,
            'is_differential': selection_pct < 25,
            'confidence': 'high' if expected > 60 else ('medium' if expected > 40 else 'low'),
            'reason': reason,
            'form': form.form_rating if form else 'avg',
        }

    def _base_points(self, player: Player) -> float:
        base = {
            'BAT': 45, 'BOWL': 42, 'AR': 55, 'WK': 48,
        }.get(player.role, 40)
        return float(base)

    def _build_xi(self, scored: list, match: Match) -> list:
        xi = []
        team1_count = 0
        team2_count = 0
        roles = {'Batsman': 0, 'Bowler': 0, 'All Rounder': 0, 'Wicket Keeper': 0}
        min_roles = {'Batsman': 3, 'Bowler': 3, 'All Rounder': 1, 'Wicket Keeper': 1}
        max_roles = {'Batsman': 5, 'Bowler': 5, 'All Rounder': 3, 'Wicket Keeper': 2}

        for player in scored:
            if len(xi) >= 11:
                break
            team = player['team']
            role = player['role']
            t1 = team == match.team1.short_name
            t2 = team == match.team2.short_name
            if t1 and team1_count >= 7:
                continue
            if t2 and team2_count >= 7:
                continue
            if roles.get(role, 0) >= max_roles.get(role, 5):
                continue
            xi.append(player)
            roles[role] = roles.get(role, 0) + 1
            if t1:
                team1_count += 1
            else:
                team2_count += 1

        return xi

    def _reason(self, player: Player, form, expected: float) -> str:
        reasons = []
        if form and form.form_rating == 'hot':
            reasons.append(f"{player.name} last 5 matches me aag laga raha hai")
        elif form and form.form_rating == 'cold':
            reasons.append(f"{player.name} ka form thoda down hai")
        if expected > 65:
            reasons.append("high expected points due to favorable conditions")
        if player.role == 'AR':
            reasons.append("all-rounder hone ki wajah se double opportunity milti hai")
        return (", aur ".join(reasons) + ".") if reasons else f"{player.name} solid pick hai."

    def _generate_tip(self, xi: list, match: Match) -> str:
        if not xi:
            return "Koi players select nahi hue — playing XI confirm hone ka wait karo!"
        top = xi[0]
        return f"Captain pick: {top['name']} ({top['expected_points']} expected points). Aaj unka din lag raha hai!"
