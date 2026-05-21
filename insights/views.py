from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from matches.models import Match, Innings
from players.models import PlayerStats
from .models import Insight, TurningPoint, KeyBattle
from .serializers import InsightSerializer, TurningPointSerializer, KeyBattleSerializer
from .services import InsightEngine


engine = InsightEngine()


class NarratorAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        fan_mode = request.query_params.get('mode', 'casual')

        if not match_id:
            match = Match.objects.filter(status='live').first()
            if not match:
                return Response({'error': 'No live match found'}, status=404)
            match_id = match.id
        else:
            match = get_object_or_404(Match, pk=match_id)

        live_innings = match.innings.filter(is_completed=False).first()
        if not live_innings:
            live_innings = match.innings.order_by('-innings_number').first()

        context = {
            'team1': match.team1.short_name,
            'team2': match.team2.short_name,
            'score': f"{live_innings.total_runs}/{live_innings.wickets}" if live_innings else '0/0',
            'overs': live_innings.overs_completed if live_innings else 0,
            'rrr': live_innings.required_run_rate if live_innings else 0,
            'crr': live_innings.current_run_rate if live_innings else 0,
            'batsman': 'Current Batsman',
            'strike_rate': 130,
            'last_ball': 'Last ball',
        }

        narratives = engine.generate_narrator(context)

        # Save to DB
        content_map = {'casual': narratives['casual'], 'expert': narratives['expert']}
        Insight.objects.create(
            match=match,
            insight_type='narrator',
            content=narratives['casual'],
            content_expert=narratives['expert'],
            content_fantasy=narratives['fantasy'],
            over_number=live_innings.overs_completed if live_innings else 0,
        )

        return Response({
            'match_id': match_id,
            'insight': narratives.get(fan_mode, narratives['casual']),
            'casual': narratives['casual'],
            'expert': narratives['expert'],
            'fantasy': narratives['fantasy'],
            'fan_mode': fan_mode,
            'over': live_innings.overs_completed if live_innings else 0,
            'next_refresh_in': 15,
        })


class KeyBattlesAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        battles = KeyBattle.objects.filter(match_id=match_id)
        serializer = KeyBattleSerializer(battles, many=True)
        return Response({
            'match_id': match_id,
            'count': battles.count(),
            'key_battles': serializer.data
        })


class FinalSummaryAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        match = get_object_or_404(Match, pk=match_id)

        top_stats = PlayerStats.objects.filter(match=match).order_by('-impact_score')[:5]
        top_bat = top_stats.filter(player__role__in=['BAT', 'WK', 'AR']).first()
        top_bowl = top_stats.filter(player__role__in=['BOWL', 'AR']).first()

        turning_points = TurningPoint.objects.filter(match=match).values_list('description', flat=True)

        summary_data = {
            'winner': match.winner.name if match.winner else 'TBD',
            'result': match.result or 'Match in progress',
            'top_batsman': f"{top_bat.player.name} ({top_bat.runs_scored}*)" if top_bat else 'TBD',
            'top_bowler': f"{top_bowl.player.name} ({top_bowl.wickets_taken}/{top_bowl.runs_conceded})" if top_bowl else 'TBD',
            'key_moments': list(turning_points[:3]),
        }

        summary = engine.generate_final_summary(summary_data)

        top_performers = []
        for s in top_stats[:5]:
            top_performers.append({
                'player_id': s.player.id,
                'name': s.player.name,
                'team': s.player.team.short_name,
                'role': s.player.get_role_display(),
                'impact_score': s.impact_score,
                'batting': f"{s.runs_scored}{'*' if s.is_not_out else ''} ({s.balls_faced})" if s.balls_faced > 0 else '-',
                'bowling': f"{s.wickets_taken}/{s.runs_conceded}" if s.overs_bowled > 0 else '-',
            })

        return Response({
            'match_id': match_id,
            'match_title': match.title,
            'status': match.status,
            'result': match.result,
            'summary': summary,
            'top_performers': top_performers,
            'turning_points': list(turning_points),
        })


def insights_page_view(request):
    match_id = request.GET.get('match')
    if match_id:
        match = get_object_or_404(Match, pk=match_id)
    else:
        match = Match.objects.filter(status='live').first()
    insights = Insight.objects.filter(match=match).order_by('-generated_at')[:20] if match else []
    return render(request, 'insights/list.html', {'match': match, 'insights': insights})
