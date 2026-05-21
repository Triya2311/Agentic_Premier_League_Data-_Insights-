import os
import json
import logging

logger = logging.getLogger(__name__)

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

from django.conf import settings


class InsightEngine:
    """
    AI-powered Hinglish insight generator using Google Gemini.
    Falls back to rule-based insights when API is unavailable.
    """

    def __init__(self):
        self.ai_available = False
        if GEMINI_AVAILABLE and settings.GEMINI_API_KEY:
            try:
                genai.configure(api_key=settings.GEMINI_API_KEY)
                self.model = genai.GenerativeModel('gemini-pro')
                self.ai_available = True
            except Exception as e:
                logger.warning(f"Gemini setup failed: {e}")

    def _call_ai(self, prompt: str, fallback: str) -> str:
        if not self.ai_available:
            return fallback
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return fallback

    def generate_narrator(self, context: dict) -> dict:
        team1 = context.get('team1', 'Team A')
        team2 = context.get('team2', 'Team B')
        score = context.get('score', '0/0')
        overs = context.get('overs', '0.0')
        rrr = context.get('rrr', 0)
        crr = context.get('crr', 0)
        batsman = context.get('batsman', 'Batsman')
        sr = context.get('strike_rate', 0)
        last_ball = context.get('last_ball', '')

        # Casual Hinglish
        prompt_casual = f"""
You are an excited cricket commentator who speaks Hinglish (mix of Hindi and English naturally).
Generate exactly 2-3 sentences of live commentary for this match situation.

Match: {team1} vs {team2}
Score: {score} ({overs} overs)
Required Rate: {rrr}
Current Rate: {crr}
Star Batsman: {batsman} (SR: {sr})
Last Ball: {last_ball}

Rules:
- Mix Hindi and English naturally (e.g., "Kya shot tha!", "ye over kaafi tight raha")
- Keep it exciting and emotional
- Max 50 words total
- No bullet points, just flowing sentences
"""
        rate_diff = rrr - crr if rrr > 0 else 0
        if rate_diff > 3:
            fallback_casual = f"{batsman} ke liye ab mushkil ho raha hai! RRR {rrr:.1f} — bahut zyada hai. {team2} ka pressure badh raha hai!"
        elif rate_diff < -2:
            fallback_casual = f"Kya batting hai! {batsman} ne match apne haath me le liya. {team1} ke fans jhoom rahe hain!"
        else:
            fallback_casual = f"Mazedar match chal raha hai! {batsman} ({sr:.0f} SR) aur {team1} ka momentum acha hai. {overs} overs me {score}!"

        # Expert English
        prompt_expert = f"""
Generate professional cricket analysis for: {team1} vs {team2}, Score {score} in {overs} overs.
RRR: {rrr}, CRR: {crr}, Key batsman: {batsman} at SR {sr}.
2 sentences max, analytical tone, mention specific metrics.
"""
        fallback_expert = f"Current run rate of {crr:.2f} vs required {rrr:.2f} — {'manageable' if crr >= rrr else 'challenging'} equation for {team1}. {batsman}'s strike rate of {sr:.1f} is {'excellent' if sr > 140 else 'below par'} for this phase."

        casual = self._call_ai(prompt_casual, fallback_casual)
        expert = self._call_ai(prompt_expert, fallback_expert)

        return {
            'casual': casual,
            'expert': expert,
            'fantasy': f"Fantasy tip: {batsman} ke {sr:.0f} SR se lagta hai aaj acche points milenge!",
        }

    def generate_over_summary(self, over_data: dict) -> str:
        runs = over_data.get('runs', 0)
        wickets = over_data.get('wickets', 0)
        bowler = over_data.get('bowler', 'Bowler')
        over_num = over_data.get('over_number', 0)

        prompt = f"""
Over {over_num} complete. Runs: {runs}, Wickets: {wickets}, Bowler: {bowler}.
Write 1 short exciting Hinglish sentence (max 15 words) summarizing this over.
Examples: "Kya over tha! 12 runs aur 1 wicket — bilkul entertaining!"
"""
        if wickets > 0:
            fallback = f"Wicket! {bowler} ne {wickets} wicket li {runs} runs me — kya over tha!"
        elif runs >= 15:
            fallback = f"Boundary bonanza! {runs} runs — {bowler} ko maafi maangni padegi!"
        elif runs <= 4:
            fallback = f"Tight over! Sirf {runs} runs — {bowler} ne kamal kar diya!"
        else:
            fallback = f"Over {over_num}: {runs} runs, {wickets} wickets — balanced over raha."

        return self._call_ai(prompt, fallback)

    def generate_key_battle(self, batsman_name: str, bowler_name: str, stats: dict) -> str:
        avg = stats.get('batsman_avg', 35)
        eco = stats.get('bowler_economy', 8)
        prev_dismissals = stats.get('dismissals', 0)

        prompt = f"""
Cricket matchup: {batsman_name} (avg vs this bowler type: {avg}) vs {bowler_name} (economy: {eco}).
Previous dismissals: {prev_dismissals}
Write 2 sentences in Hinglish predicting this battle's outcome. Be dramatic!
"""
        if prev_dismissals >= 2:
            fallback = f"{bowler_name} ne pehle bhi {batsman_name} ko out kiya hai! Aaj phir wahi drama dekhne ko milega — edge-of-seat battle!"
        elif avg > 45:
            fallback = f"{batsman_name} is batting ke beeshmah hain! {bowler_name} ke liye aaj mushkil ghadi aane wali hai!"
        else:
            fallback = f"{batsman_name} vs {bowler_name} — aaj ka sabse exciting battle! Koi bhi jeet sakta hai!"

        return self._call_ai(prompt, fallback)

    def generate_final_summary(self, match_data: dict) -> dict:
        winner = match_data.get('winner', 'Team')
        result = match_data.get('result', '')
        top_bat = match_data.get('top_batsman', '')
        top_bowl = match_data.get('top_bowler', '')
        key_moments = match_data.get('key_moments', [])

        prompt = f"""
Match complete! Generate Hinglish final summary:
Winner: {winner}
Result: {result}
Top Batsman: {top_bat}
Top Bowler: {top_bowl}
Key Moments: {', '.join(key_moments)}

Return a JSON with keys:
- headline: (1 exciting line in Hinglish)
- match_story: (3-4 sentences in Hinglish)
- player_of_match_reason: (1-2 sentences in Hinglish)
- key_stat: (1 surprising stat)
"""
        fallback = {
            'headline': f"{winner} ne amazing jeet haasil ki! Kya match tha!",
            'match_story': f"{winner} ne aaj {result}. {top_bat} ki batting outstanding thi. {top_bowl} ne bowling me kamal kar diya. Yeh match fans yaad rakhenge!",
            'player_of_match_reason': f"{top_bat} ki performance ne match decide kar diya — outstanding innings!",
            'key_stat': f"{winner} ne aaj season ki best performance di!",
        }

        if self.ai_available:
            try:
                response = self.model.generate_content(prompt)
                text = response.text.strip()
                if text.startswith('{'):
                    return json.loads(text)
            except Exception:
                pass
        return fallback

    def generate_player_spotlight(self, player_name: str, stats: dict) -> str:
        runs = stats.get('runs', 0)
        sr = stats.get('sr', 0)
        wickets = stats.get('wickets', 0)
        impact = stats.get('impact', 0)

        if impact >= 80:
            return f"{player_name} aaj MATCH WINNER lag rahe hain! {runs} runs {sr:.0f} SR par — devastating batting! Unka impact score {impact}/100 hai!"
        elif wickets >= 3:
            return f"{player_name} ki bowling ne match ka rukh mod diya! {wickets} wickets aur team ka backbone ban gaye aaj!"
        else:
            return f"{player_name} aaj team ke liye steady contribution de rahe hain. Keep watching!"
