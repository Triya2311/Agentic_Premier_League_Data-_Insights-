from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .services import SocialPostService

service = SocialPostService()


class GeneratePostAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        post_type = request.data.get('type', 'general')
        platform = request.data.get('platform', 'twitter')
        context = request.data.get('context', {})

        if not context:
            context = {
                'team1': 'CSK',
                'team2': 'GT',
                'winner': request.data.get('winner', 'CSK'),
                'result': request.data.get('result', 'won by 6 wickets'),
                'player': request.data.get('player', 'Ruturaj Gaikwad'),
                'runs': request.data.get('runs', 103),
                'balls': request.data.get('balls', 61),
                'wickets': request.data.get('wickets', 3),
            }

        if platform == 'all':
            posts = service.generate_all_platforms(post_type, context)
        else:
            posts = service.generate_post(post_type, context, platform)

        return Response({'success': True, 'posts': posts})
