from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Match, Innings, Over
from .serializers import LiveMatchSerializer, MatchListSerializer, OverSerializer


class LiveMatchAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if match_id:
            match = get_object_or_404(Match, pk=match_id)
        else:
            match = Match.objects.filter(status='live').first()
            if not match:
                match = Match.objects.filter(status='upcoming').first()
            if not match:
                return Response({'error': 'Abhi koi live match nahi hai!'}, status=404)

        serializer = LiveMatchSerializer(match)
        data = serializer.data

        # Add live batting info
        live_innings = match.innings.filter(is_completed=False).first()
        if live_innings:
            last_over = live_innings.overs.order_by('-over_number').first()
            if last_over:
                balls = last_over.balls.order_by('ball_number')
                data['last_over'] = {
                    'over_number': last_over.over_number,
                    'runs': last_over.runs,
                    'wickets': last_over.wickets,
                    'bowler': last_over.bowler.name if last_over.bowler else '',
                    'balls': [
                        {
                            'ball': b.ball_number,
                            'runs': b.runs,
                            'is_wicket': b.is_wicket,
                            'is_wide': b.is_wide,
                            'is_four': b.is_four,
                            'is_six': b.is_six,
                            'display': 'W' if b.is_wicket else ('Wd' if b.is_wide else str(b.runs))
                        }
                        for b in balls
                    ]
                }

        return Response(data)


class MatchListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        status_filter = request.query_params.get('status', 'all')
        matches = Match.objects.all()
        if status_filter != 'all':
            matches = matches.filter(status=status_filter)
        serializer = MatchListSerializer(matches, many=True)
        return Response({'count': matches.count(), 'matches': serializer.data})


class OverSummaryAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        innings_num = request.query_params.get('innings', 1)
        limit = int(request.query_params.get('limit', 5))

        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        try:
            innings = Innings.objects.get(match_id=match_id, innings_number=innings_num)
        except Innings.DoesNotExist:
            return Response({'error': 'Innings not found'}, status=404)

        overs = innings.overs.order_by('-over_number')[:limit]
        serializer = OverSerializer(overs, many=True)
        return Response({
            'match_id': match_id,
            'innings': innings_num,
            'total_runs': innings.total_runs,
            'wickets': innings.wickets,
            'overs': serializer.data
        })


class TurningPointsAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            return Response({'error': 'match parameter required'}, status=400)

        from insights.models import TurningPoint
        from insights.serializers import TurningPointSerializer
        points = TurningPoint.objects.filter(match_id=match_id).order_by('over_number')
        serializer = TurningPointSerializer(points, many=True)
        return Response({'match_id': match_id, 'turning_points': serializer.data})


# Template views
def home_view(request):
    live_match = Match.objects.filter(status='live').first()
    upcoming = Match.objects.filter(status='upcoming').order_by('match_date')[:3]
    completed = Match.objects.filter(status='completed').order_by('-match_date')[:3]
    return render(request, 'home.html', {
        'live_match': live_match,
        'upcoming_matches': upcoming,
        'completed_matches': completed,
    })


def live_dashboard_view(request, pk=None):
    if pk:
        match = get_object_or_404(Match, pk=pk)
    else:
        match = Match.objects.filter(status='live').first()
        if not match:
            match = Match.objects.filter(status='upcoming').first()
    if not match:
        return render(request, 'match/no_match.html')
    return render(request, 'match/live_dashboard.html', {'match': match})


def final_summary_view(request, pk):
    match = get_object_or_404(Match, pk=pk, status='completed')
    return render(request, 'match/final_summary.html', {'match': match})
