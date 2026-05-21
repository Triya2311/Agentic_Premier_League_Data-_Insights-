/* ============================================
   FanPulse AI — API Helper Layer
   All fetch calls go through here
   ============================================ */

const API = {
    base: '/api',

    get: async (endpoint, params = {}) => {
        const url = new URL(API.base + endpoint, window.location.origin);
        Object.entries(params).forEach(([k, v]) => url.searchParams.set(k, v));
        const res = await fetch(url.toString(), {
            headers: { 'Accept': 'application/json' }
        });
        if (!res.ok) throw new Error(`API error: ${res.status}`);
        return res.json();
    },

    post: async (endpoint, data = {}) => {
        const token = document.cookie.match(/csrftoken=([^;]+)/)?.[1] || '';
        const res = await fetch(API.base + endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': token,
            },
            body: JSON.stringify(data),
        });
        if (!res.ok) throw new Error(`API error: ${res.status}`);
        return res.json();
    },

    put: async (endpoint, data = {}) => {
        const token = document.cookie.match(/csrftoken=([^;]+)/)?.[1] || '';
        const res = await fetch(API.base + endpoint, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': token,
            },
            body: JSON.stringify(data),
        });
        if (!res.ok) throw new Error(`API error: ${res.status}`);
        return res.json();
    },

    // Shorthand methods
    liveMatch: (matchId) => API.get('/match/live/', { match: matchId }),
    winProbability: (matchId) => API.get('/prediction/win-probability/', { match: matchId }),
    momentum: (matchId) => API.get('/match/momentum/', { match: matchId }),
    pressure: (matchId) => API.get('/match/pressure-index/', { match: matchId }),
    narrator: (matchId, mode = 'casual') => API.get('/insights/narrator/', { match: matchId, mode }),
    overSummary: (matchId, limit = 5) => API.get('/match/over-summary/', { match: matchId, limit }),
    keyBattles: (matchId) => API.get('/match/key-battles/', { match: matchId }),
    turningPoints: (matchId) => API.get('/match/turning-points/', { match: matchId }),
    smartCard: (playerId, mode = 'casual') => API.get(`/player/${playerId}/smart-card/`, { mode }),
    fantasy: (matchId) => API.get('/fantasy/suggestions/', { match: matchId }),
    finalSummary: (matchId) => API.get('/match/final-summary/', { match: matchId }),
    setFanMode: (mode) => API.put('/user/fan-mode/', { fan_mode: mode }),
};
