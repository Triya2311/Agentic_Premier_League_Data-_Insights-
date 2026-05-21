from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from matches.models import Match
from .services import FantasyAssistantService


service = FantasyAssistantService()


class FantasySuggestionsAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        match_id = request.query_params.get('match')
        if not match_id:
            match = Match.objects.filter(status__in=['live', 'upcoming']).first()
            if not match:
                return Response({'error': 'No active match found'}, status=404)
            match_id = match.id

        result = service.get_suggestions(int(match_id))
        return Response(result)


def fantasy_view(request):
    match_id = request.GET.get('match')
    matches = Match.objects.filter(status__in=['upcoming', 'live']).order_by('match_date')
    selected_match = None
    if match_id:
        selected_match = get_object_or_404(Match, pk=match_id)
    elif matches.exists():
        selected_match = matches.first()

    return render(request, 'fantasy/assistant.html', {
        'match': selected_match,
        'matches': matches,
    })
