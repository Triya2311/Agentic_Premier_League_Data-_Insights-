from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import Team, TeamStats
from .serializers import TeamSerializer, TeamStatsSerializer


class TeamListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        teams = Team.objects.filter(is_active=True)
        serializer = TeamSerializer(teams, many=True, context={'request': request})
        return Response(serializer.data)


class TeamDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        try:
            team = Team.objects.get(pk=pk)
        except Team.DoesNotExist:
            return Response({'error': 'Team not found'}, status=404)
        serializer = TeamSerializer(team, context={'request': request})
        return Response(serializer.data)


class TeamStatsView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        season = request.query_params.get('season', 2025)
        stats = TeamStats.objects.filter(team_id=pk, season=season).first()
        if not stats:
            return Response({'error': 'Stats not found for this season'}, status=404)
        serializer = TeamStatsSerializer(stats)
        return Response(serializer.data)
