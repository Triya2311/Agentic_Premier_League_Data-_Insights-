class WinProbabilityEngine:
    """
    Rule-based hybrid win probability engine.
    Uses RRR, wickets, overs, batting quality to calculate real-time win %.
    """

    def calculate(self, match_state: dict) -> dict:
        target = match_state.get('target', 0)
        current_score = match_state.get('current_score', 0)
        wickets = match_state.get('wickets', 0)
        overs = match_state.get('overs', 0)
        batting_team = match_state.get('batting_team', '')

        if not target or target == 0:
            return self._first_innings_prob(match_state)

        runs_remaining = target - current_score
        wickets_remaining = 10 - wickets
        balls_remaining = round((20 - overs) * 6)

        if balls_remaining <= 0 or wickets_remaining <= 0:
            batting_wins = runs_remaining <= 0
            return {
                'batting_team_prob': 95 if batting_wins else 5,
                'bowling_team_prob': 5 if batting_wins else 95,
                'confidence': 'certain',
                'key_factor': 'Match over!',
            }

        rrr = (runs_remaining / balls_remaining) * 6 if balls_remaining > 0 else 99
        crr = (current_score / overs) if overs > 0 else 0

        base_prob = self._rrr_to_probability(rrr, wickets_remaining)
        batting_quality = self._batting_quality_factor(wickets_remaining, overs)
        time_factor = self._time_factor(balls_remaining)

        raw_prob = base_prob * batting_quality * time_factor
        batting_prob = round(max(5.0, min(95.0, raw_prob * 100)), 1)
        bowling_prob = round(100 - batting_prob, 1)

        return {
            'batting_team': batting_team,
            'batting_team_prob': batting_prob,
            'bowling_team_prob': bowling_prob,
            'confidence': self._confidence(balls_remaining, wickets_remaining),
            'key_factor': self._key_factor(rrr, wickets_remaining, crr),
            'rrr': round(rrr, 2),
            'crr': round(crr, 2),
            'runs_remaining': runs_remaining,
            'balls_remaining': balls_remaining,
            'wickets_remaining': wickets_remaining,
        }

    def _first_innings_prob(self, state):
        score = state.get('current_score', 0)
        overs = state.get('overs', 0)
        wickets = state.get('wickets', 0)
        projected = (score / overs * 20) if overs > 0 else 0
        if projected >= 185:
            t1_prob = 68
        elif projected >= 165:
            t1_prob = 60
        elif projected >= 145:
            t1_prob = 52
        else:
            t1_prob = 45
        t1_prob -= wickets * 1.5
        t1_prob = max(30, min(70, t1_prob))
        return {
            'batting_team_prob': round(t1_prob, 1),
            'bowling_team_prob': round(100 - t1_prob, 1),
            'confidence': 'low',
            'key_factor': f"1st innings — projected score ~{int(projected)}",
        }

    def _rrr_to_probability(self, rrr, wickets):
        if rrr <= 5.0:  return 0.88
        elif rrr <= 6.0:  return 0.78
        elif rrr <= 7.0:  return 0.65
        elif rrr <= 8.0:  return 0.52
        elif rrr <= 9.0:  return 0.40
        elif rrr <= 10.0: return 0.30
        elif rrr <= 12.0: return 0.18
        elif rrr <= 15.0: return 0.08
        else: return 0.03

    def _batting_quality_factor(self, wickets_remaining, overs):
        if wickets_remaining >= 8: return 1.10
        elif wickets_remaining >= 6: return 1.02
        elif wickets_remaining >= 4: return 0.92
        elif wickets_remaining >= 2: return 0.80
        else: return 0.65

    def _time_factor(self, balls_remaining):
        if balls_remaining > 60: return 1.05
        elif balls_remaining > 30: return 1.00
        elif balls_remaining > 12: return 0.95
        else: return 0.90

    def _confidence(self, balls_remaining, wickets_remaining):
        if balls_remaining < 12 or wickets_remaining <= 2:
            return 'high'
        elif balls_remaining < 36:
            return 'medium'
        return 'low'

    def _key_factor(self, rrr, wickets, crr):
        if rrr > 12:
            return f"RRR {rrr:.1f} — bahut mushkil chase hai!"
        if wickets <= 2:
            return "Sirf 2 wicket bachi hain — bowling team dominant!"
        if rrr < crr:
            return f"CRR ({crr:.1f}) > RRR ({rrr:.1f}) — batting team aaram se jeet sakti hai!"
        return f"Balanced game — RRR {rrr:.1f} manageable hai."


class MomentumEngine:
    """
    Momentum score 0-100 based on last N overs performance.
    """
    WINDOW = 3

    def calculate(self, innings_overs: list, team_name: str) -> dict:
        if not innings_overs:
            return {'team': team_name, 'momentum_score': 50.0, 'trend': 'stable', 'label': 'Balanced'}

        recent = innings_overs[-self.WINDOW:]
        runs = sum(o.get('runs', 0) for o in recent)
        wickets = sum(o.get('wickets', 0) for o in recent)
        fours = sum(o.get('fours', 0) for o in recent)
        sixes = sum(o.get('sixes', 0) for o in recent)

        base = (runs / len(recent)) * 5
        boundary_bonus = (fours * 2) + (sixes * 4)
        wicket_penalty = wickets * 10

        score = base + boundary_bonus - wicket_penalty + 20
        score = round(max(0, min(100, score)), 1)

        if len(innings_overs) >= 2:
            prev = innings_overs[-(self.WINDOW + 1):-self.WINDOW]
            prev_runs = sum(o.get('runs', 0) for o in prev) if prev else runs
            trend = 'rising' if runs > prev_runs else ('falling' if runs < prev_runs else 'stable')
        else:
            trend = 'stable'

        return {
            'team': team_name,
            'momentum_score': score,
            'trend': trend,
            'label': self._label(score),
            'last_n_runs': runs,
            'last_n_wickets': wickets,
            'boundaries': fours + sixes,
        }

    def _label(self, score):
        if score >= 78: return 'Dominating!'
        elif score >= 58: return 'In Control'
        elif score >= 42: return 'Balanced'
        elif score >= 25: return 'Struggling'
        else: return 'Under Pressure!'


class PressureIndexEngine:
    """
    Batting and bowling pressure scores 0-100.
    """

    def batting_pressure(self, innings_state: dict) -> dict:
        rrr = innings_state.get('rrr', 0)
        crr = innings_state.get('crr', 0)
        wickets = innings_state.get('wickets', 0)
        overs = innings_state.get('overs', 0)

        rate_pressure = min(40, max(0, (rrr - crr) * 8))
        wicket_pressure = wickets * 7
        time_pressure = max(0, (overs - 10) * 1.5)

        total = min(100, (rate_pressure + wicket_pressure + time_pressure) / 2.2)
        return {
            'score': round(total, 1),
            'label': self._label(total),
            'color': self._color(total),
            'factors': {
                'rate_gap': round(rate_pressure, 1),
                'wickets_lost': round(wicket_pressure, 1),
                'time': round(time_pressure, 1),
            }
        }

    def bowling_pressure(self, innings_state: dict) -> dict:
        economy = innings_state.get('economy', 8)
        balls_since_wicket = innings_state.get('balls_since_wicket', 0)
        partnership = innings_state.get('partnership_runs', 0)

        eco_pressure = max(0, (economy - 7.5) * 8)
        partnership_pressure = min(40, partnership * 0.4)
        drought_pressure = min(30, balls_since_wicket * 0.6)

        total = min(100, (eco_pressure + partnership_pressure + drought_pressure) / 2.2)
        return {
            'score': round(total, 1),
            'label': self._label(total),
            'color': self._color(total),
        }

    def _label(self, score):
        if score >= 80: return 'Critical Pressure!'
        elif score >= 60: return 'High Pressure'
        elif score >= 40: return 'Moderate'
        elif score >= 20: return 'Low Pressure'
        else: return 'Comfortable'

    def _color(self, score):
        if score >= 80: return '#FF4444'
        elif score >= 60: return '#FF8C00'
        elif score >= 40: return '#FFD700'
        else: return '#44BB44'


class ImpactScoreEngine:
    """
    Calculates per-player impact score 0-100 for a given match.
    """

    def calculate(self, player, stats) -> float:
        role = player.role
        score = 0.0

        if role in ('BAT', 'WK'):
            score = self._batting_impact(stats)
        elif role == 'BOWL':
            score = self._bowling_impact(stats)
        elif role == 'AR':
            bat = self._batting_impact(stats) * 0.55
            bowl = self._bowling_impact(stats) * 0.55
            score = bat + bowl

        # Fielding bonus
        score += (stats.catches + stats.run_outs) * 3 + stats.stumpings * 4

        return round(min(100, max(0, score)), 1)

    def _batting_impact(self, s):
        runs_score = min(40, s.runs_scored * 0.4)
        sr_bonus = max(0, (s.strike_rate - 120) / 80 * 20) if s.balls_faced >= 10 else 0
        boundary_score = s.fours * 1.5 + s.sixes * 2.5
        return runs_score + sr_bonus + boundary_score

    def _bowling_impact(self, s):
        wicket_score = s.wickets_taken * 14
        eco_bonus = max(0, (9.0 - s.economy) * 4) if s.overs_bowled >= 2 else 0
        dot_bonus = s.dot_balls * 0.5
        maiden_bonus = s.maidens * 4
        return wicket_score + eco_bonus + dot_bonus + maiden_bonus
