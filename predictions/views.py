from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404
from matches.models import Match, Innings
from .models import WinProbability, MomentumSnapshot
from .services import WinProbabilityEngine, MomentumEngine, PressureIndexEngine


class WinProbabilityAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        match = get_object_or_404(Match, pk=match_id)
        innings_list = match.innings.all().order_by('innings_number')

        if innings_list.count() < 2:
            return Response({'message': 'Second innings not started yet', 'data': None})

        innings2 = innings_list.filter(innings_number=2).first()
        if not innings2:
            return Response({'message': 'Second innings not started yet'})

        engine = WinProbabilityEngine()
        state = {
            'target': innings2.target or 0,
            'current_score': innings2.total_runs,
            'wickets': innings2.wickets,
            'overs': innings2.overs_completed,
            'batting_team': innings2.batting_team.short_name,
        }
        result = engine.calculate(state)

        # History
        history = WinProbability.objects.filter(match=match).order_by('over_number')
        hist_data = [
            {
                'over': h.over_number,
                'team1': h.team1_probability,
                'team2': h.team2_probability,
            }
            for h in history
        ]

        # Save current snapshot
        WinProbability.objects.create(
            match=match,
            over_number=innings2.overs_completed,
            team1_probability=result['batting_team_prob'] if innings2.batting_team == match.team1 else result['bowling_team_prob'],
            team2_probability=result['bowling_team_prob'] if innings2.batting_team == match.team1 else result['batting_team_prob'],
            factors=result,
        )

        return Response({
            'match_id': match_id,
            'match_title': match.title,
            'team1': {
                'name': match.team1.short_name,
                'probability': result['batting_team_prob'] if innings2.batting_team == match.team1 else result['bowling_team_prob'],
                'color': match.team1.primary_color,
            },
            'team2': {
                'name': match.team2.short_name,
                'probability': result['bowling_team_prob'] if innings2.batting_team == match.team1 else result['batting_team_prob'],
                'color': match.team2.primary_color,
            },
            'key_factor': result.get('key_factor', ''),
            'confidence': result.get('confidence', 'medium'),
            'history': hist_data,
        })


class MomentumAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        match = get_object_or_404(Match, pk=match_id)
        engine = MomentumEngine()

        results = {}
        for innings in match.innings.all().order_by('innings_number'):
            overs_data = [
                {
                    'over': o.over_number,
                    'runs': o.runs,
                    'wickets': o.wickets,
                    'fours': o.fours,
                    'sixes': o.sixes,
                }
                for o in innings.overs.order_by('over_number')
            ]
            team_key = innings.batting_team.short_name.lower()
            results[team_key] = engine.calculate(overs_data, innings.batting_team.short_name)

        history = MomentumSnapshot.objects.filter(match=match).order_by('over_number')
        hist_data = [
            {'over': h.over_number, 'team1': h.team1_momentum, 'team2': h.team2_momentum}
            for h in history
        ]

        return Response({
            'match_id': match_id,
            'team1': match.team1.short_name,
            'team2': match.team2.short_name,
            'momentum': results,
            'history': hist_data,
        })


class PressureIndexAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        match = get_object_or_404(Match, pk=match_id)
        engine = PressureIndexEngine()

        live_innings = match.innings.filter(is_completed=False).first()
        if not live_innings:
            live_innings = match.innings.order_by('-innings_number').first()

        if not live_innings:
            return Response({'message': 'No innings data'})

        bat_state = {
            'rrr': live_innings.required_run_rate,
            'crr': live_innings.current_run_rate,
            'wickets': live_innings.wickets,
            'overs': live_innings.overs_completed,
        }
        bowl_state = {
            'economy': live_innings.current_run_rate,
            'balls_since_wicket': 0,
            'partnership_runs': 0,
        }

        bat_pressure = engine.batting_pressure(bat_state)
        bowl_pressure = engine.bowling_pressure(bowl_state)

        return Response({
            'match_id': match_id,
            'batting_team': live_innings.batting_team.short_name,
            'batting_pressure': bat_pressure,
            'bowling_pressure': bowl_pressure,
            'over': live_innings.overs_completed,
        })
