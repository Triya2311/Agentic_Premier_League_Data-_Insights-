from django.urls import path
from matches.views import LiveMatchAPIView, MatchListAPIView, OverSummaryAPIView, TurningPointsAPIView
from predictions.views import WinProbabilityAPIView, MomentumAPIView, PressureIndexAPIView
from insights.views import NarratorAPIView, KeyBattlesAPIView, FinalSummaryAPIView
from players.views import (
    PlayerListAPIView, PlayerSearchAPIView, PlayerSmartCardAPIView,
    PlayerFormAPIView, PlayerCompareAPIView, ImpactScoreAPIView
)
from fantasy.views import FantasySuggestionsAPIView
from accounts.views import FanModeAPIView, RegisterAPIView, ProfileAPIView
from social.views import GeneratePostAPIView

urlpatterns = [
    # ── Match APIs ──────────────────────────────────────────
    path('match/live/', LiveMatchAPIView.as_view(), name='api_live_match'),
    path('match/list/', MatchListAPIView.as_view(), name='api_match_list'),
    path('match/over-summary/', OverSummaryAPIView.as_view(), name='api_over_summary'),
    path('match/turning-points/', TurningPointsAPIView.as_view(), name='api_turning_points'),
    path('match/key-battles/', KeyBattlesAPIView.as_view(), name='api_key_battles'),
    path('match/final-summary/', FinalSummaryAPIView.as_view(), name='api_final_summary'),

    # ── Prediction APIs ──────────────────────────────────────
    path('prediction/win-probability/', WinProbabilityAPIView.as_view(), name='api_win_prob'),
    path('match/momentum/', MomentumAPIView.as_view(), name='api_momentum'),
    path('match/pressure-index/', PressureIndexAPIView.as_view(), name='api_pressure'),

    # ── Insight APIs ─────────────────────────────────────────
    path('insights/narrator/', NarratorAPIView.as_view(), name='api_narrator'),

    # ── Player APIs ──────────────────────────────────────────
    path('player/list/', PlayerListAPIView.as_view(), name='api_player_list'),
    path('player/search/', PlayerSearchAPIView.as_view(), name='api_player_search'),
    path('player/compare/', PlayerCompareAPIView.as_view(), name='api_player_compare'),
    path('player/impact-score/', ImpactScoreAPIView.as_view(), name='api_impact_score'),
    path('player/<int:pk>/smart-card/', PlayerSmartCardAPIView.as_view(), name='api_smart_card'),
    path('player/form/<int:pk>/', PlayerFormAPIView.as_view(), name='api_player_form'),

    # ── Fantasy APIs ─────────────────────────────────────────
    path('fantasy/suggestions/', FantasySuggestionsAPIView.as_view(), name='api_fantasy'),

    # ── User APIs ────────────────────────────────────────────
    path('user/fan-mode/', FanModeAPIView.as_view(), name='api_fan_mode'),
    path('user/register/', RegisterAPIView.as_view(), name='api_register'),
    path('user/profile/', ProfileAPIView.as_view(), name='api_profile'),

    # ── Social APIs ──────────────────────────────────────────
    path('social/generate-post/', GeneratePostAPIView.as_view(), name='api_generate_post'),
]
