from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Player, PlayerStats, PlayerForm, CareerStats
from .serializers import (
    PlayerListSerializer, PlayerSmartCardSerializer,
    PlayerFormSerializer, PlayerStatsSerializer
)
from predictions.services import ImpactScoreEngine


class PlayerListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        team_id = request.query_params.get('team')
        role = request.query_params.get('role')
        playing_xi = request.query_params.get('playing_xi')

        players = Player.objects.all()
        if team_id:
            players = players.filter(team_id=team_id)
        if role:
            players = players.filter(role=role)
        if playing_xi:
            players = players.filter(is_playing_xi=True)

        serializer = PlayerListSerializer(players, many=True, context={'request': request})
        return Response({'count': players.count(), 'players': serializer.data})


class PlayerSearchAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        query = request.query_params.get('q', '').strip()
        if len(query) < 2:
            return Response({'error': 'Query must be at least 2 characters', 'players': []})
        players = Player.objects.filter(name__icontains=query)[:10]
        serializer = PlayerListSerializer(players, many=True, context={'request': request})
        return Response({'query': query, 'count': players.count(), 'players': serializer.data})


class PlayerSmartCardAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        player = get_object_or_404(Player, pk=pk)
        match_id = request.query_params.get('match')
        fan_mode = request.query_params.get('mode', 'casual')

        serializer = PlayerSmartCardSerializer(player, context={'request': request})
        data = serializer.data

        # Add impact score
        engine = ImpactScoreEngine()
        if match_id:
            try:
                stats = PlayerStats.objects.get(player=player, match_id=match_id)
                data['current_match'] = PlayerStatsSerializer(stats).data
                data['impact_score'] = engine.calculate(player, stats)
            except PlayerStats.DoesNotExist:
                data['current_match'] = None
                data['impact_score'] = 0

        # Fan mode specific data
        data['fan_mode'] = fan_mode
        if fan_mode == 'casual':
            impact = data.get('impact_score', 0)
            if impact >= 80:
                data['simple_verdict'] = 'Aaj ka STAR performer! Ekdum aag laga raha hai! 🔥'
            elif impact >= 60:
                data['simple_verdict'] = 'Acha khel raha hai — team ke liye important!'
            elif impact >= 40:
                data['simple_verdict'] = 'Average performance — aur behtar kar sakta hai.'
            else:
                data['simple_verdict'] = 'Aaj ka din theek nahi raha — better luck next time!'

        elif fan_mode == 'fantasy':
            try:
                form = player.form
                last_points = form.last_5_fantasy_points
                avg_pts = sum(last_points) / len(last_points) if last_points else 0
                data['fantasy'] = {
                    'expected_points': round(avg_pts * 1.1, 1),
                    'captain_recommended': data.get('impact_score', 0) > 75,
                    'last_5_fantasy_points': last_points,
                    'differential': False,
                }
            except PlayerForm.DoesNotExist:
                data['fantasy'] = {}

        return Response(data)


class PlayerFormAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        player = get_object_or_404(Player, pk=pk)
        try:
            form = player.form
            serializer = PlayerFormSerializer(form)
            return Response({
                'player_name': player.name,
                'team': player.team.short_name,
                **serializer.data
            })
        except PlayerForm.DoesNotExist:
            return Response({'error': 'Form data not available yet'}, status=404)


class PlayerCompareAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        p1_id = request.query_params.get('p1')
        p2_id = request.query_params.get('p2')
        if not p1_id or not p2_id:
            return Response({'error': 'Provide p1 and p2 player IDs'}, status=400)

        p1 = get_object_or_404(Player, pk=p1_id)
        p2 = get_object_or_404(Player, pk=p2_id)

        def build_compare_data(player):
            data = PlayerSmartCardSerializer(player, context={'request': request}).data
            try:
                form = player.form
                data['form_data'] = PlayerFormSerializer(form).data
            except PlayerForm.DoesNotExist:
                data['form_data'] = {}
            return data

        return Response({
            'player1': build_compare_data(p1),
            'player2': build_compare_data(p2),
            'comparison_note': f'{p1.name} vs {p2.name} — Kaun behtar hai aaj?'
        })


class ImpactScoreAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        stats = PlayerStats.objects.filter(match_id=match_id).select_related('player', 'player__team')
        ranked = sorted(stats, key=lambda s: s.impact_score, reverse=True)

        result = []
        for i, s in enumerate(ranked[:10], 1):
            result.append({
                'rank': i,
                'player_id': s.player.id,
                'player_name': s.player.name,
                'team': s.player.team.short_name,
                'role': s.player.get_role_display(),
                'impact_score': s.impact_score,
                'key_contribution': f"{s.runs_scored} runs" if s.player.role in ['BAT', 'WK', 'AR'] else f"{s.wickets_taken} wickets",
            })
        return Response({'match_id': match_id, 'impact_ranking': result})


# Template views
def players_list_view(request):
    players = Player.objects.filter(is_playing_xi=True).select_related('team')
    return render(request, 'players/list.html', {'players': players})


def player_detail_view(request, pk):
    player = get_object_or_404(Player, pk=pk)
    try:
        form = player.form
    except PlayerForm.DoesNotExist:
        form = None
    try:
        career = player.career
    except CareerStats.DoesNotExist:
        career = None
    return render(request, 'players/detail.html', {
        'player': player, 'form': form, 'career': career
    })
