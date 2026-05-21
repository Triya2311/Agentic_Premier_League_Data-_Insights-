from insights.services import InsightEngine


class SocialPostService:
    """Generates social media posts in Hinglish for match highlights."""

    TEMPLATES = {
        'win': [
            "{winner} ne {result}! Kya match tha yaar! {hashtags}",
            "JEET GAYE! {winner} ka {result} - Unbelievable game! {hashtags}",
            "{winner} ne zabardast jeet haasil ki! {hashtags}",
        ],
        'century': [
            "CENTURY! {player} ne aaj {runs} runs thok diye ({balls} balls)! LEGEND! {hashtags}",
            "{player} ka century! {runs}* ({balls}) - Kya innings thi! {hashtags}",
        ],
        'wicket_haul': [
            "{player} ne {wickets} wickets li! {runs} runs deke - Kya bowling! {hashtags}",
            "FIVE-FOR! {player} = Match Winner! {hashtags}",
        ],
        'general': [
            "Aaj ka match kaafi exciting tha! {team1} vs {team2} {hashtags}",
            "Cricket fever is REAL! {team1} vs {team2} match update {hashtags}",
        ]
    }

    def generate_post(self, post_type: str, context: dict, platform: str = 'twitter') -> dict:
        import random
        templates = self.TEMPLATES.get(post_type, self.TEMPLATES['general'])
        template = random.choice(templates)

        hashtags_map = {
            'twitter': '#IPL2025 #Cricket #FanPulseAI',
            'instagram': '#IPL2025 #Cricket #FanPulseAI #CricketLovers #IPL',
            'whatsapp': '#IPL2025',
        }
        context['hashtags'] = hashtags_map.get(platform, '#IPL2025 #FanPulseAI')

        try:
            post = template.format(**context)
        except KeyError:
            post = f"Kya match tha! {context.get('team1', '')} vs {context.get('team2', '')} {context['hashtags']}"

        char_limits = {'twitter': 280, 'instagram': 2200, 'whatsapp': 1000}
        limit = char_limits.get(platform, 280)

        return {
            'platform': platform,
            'post': post[:limit],
            'char_count': len(post),
            'char_limit': limit,
            'hashtags': context['hashtags'],
        }

    def generate_all_platforms(self, post_type: str, context: dict) -> dict:
        return {
            platform: self.generate_post(post_type, context.copy(), platform)
            for platform in ['twitter', 'instagram', 'whatsapp']
        }
