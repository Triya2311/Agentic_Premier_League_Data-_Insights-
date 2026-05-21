# ⚡ FanPulse AI

> **Complex cricket data ko simple fan-friendly insights me convert karna.**

A full-stack AI-powered IPL cricket analytics platform built with Django. Real-time win probability, momentum meter, Hinglish AI narrator, player smart cards, and fantasy assistant — all in one dark-themed dashboard.

---

## 📸 Screenshots

### 🔴 Live Match Dashboard
> Real-time CSK vs GT match with Win Probability, Momentum Meter, Pressure Index, AI Narrator, Key Battles & Turning Points

![Live Match Dashboard](screenshots/live_dashboard.png)

**Features visible:**
- CSK `124/3` (14.2 Ovs) chasing GT `172/8` (20 Ovs)
- **Win Probability** — CSK 40.8% vs GT 59.2% with history line chart
- **Momentum Meter** — CSK: Balanced (50) | GT: Dominating (100)
- **Pressure Index** — Batting: 12.4/100 Comfortable | Bowling: 4.9/100
- **AI Match Narrator** — Hinglish insight updated every 15 seconds
- **Over by Over** table with AI summaries per over
- **Player Spotlight** — Top performer with runs, SR, impact score
- **Key Battles** — Ruturaj vs Rashid Khan | Shubman vs Pathirana
- **Turning Points** — Timeline with win probability change (+8%, +15%, -18.5%)
- **Bottom Stats Bar** — Run Rate, Boundaries, Extras, Overs Left

---

### 🏆 Fantasy Assistant
> AI-powered Best XI suggestions with Captain, Vice-Captain, Differentials

![Fantasy Assistant](screenshots/fantasy_assistant.png)

**Features visible:**
- Match selector — `CSK vs GT — 21 May`
- **Captain Pick** — Shubman Gill (73 expected pts) `2X multiplier`
- **Vice-Captain** — Ruturaj Gaikwad (69.6 expected pts) `1.5X multiplier`
- **Recommended XI** — 11 players with role badges, team, expected points
  - Batsmen: Shubman Gill, Ruturaj Gaikwad, David Miller, Devon Conway
  - All Rounders: Ravindra Jadeja, Moeen Ali, Shivam Dube
  - Wicket Keepers: MS Dhoni, Wriddhiman Saha
  - Batsmen: Ajinkya Rahane, Alzarri Joseph
- **Differential Picks** — Matheesha Pathirana, Mohammad Shami, Rashid Khan (20.7% owned)
- **AI Tip** — Hinglish suggestion at the bottom

---

### 👤 Admin — Players List
> Full 22-player roster for CSK & GT with roles, jersey numbers, Playing XI toggle

![Admin Players](screenshots/admin_players.png)

**Visible data:**
- 22 players across CSK & GT squads
- Columns: Name, Team, Role, Jersey Number, Is Playing XI ✅, Nationality
- **Filter sidebar** — By team, By role, By is_playing_xi, By is_overseas
- All CSK players: Ruturaj Gaikwad (31), MS Dhoni (7), Ravindra Jadeja (8), Shivam Dube (31), Moeen Ali (18), Devon Conway (88), Ajinkya Rahane (27), Matheesha Pathirana (70), Maheesh Theekshana (50), Deepak Chahar (90), Tushar Deshpande (63)
- All GT players: Shubman Gill (77), David Miller (10), Hardik Pandya (33), Wriddhiman Saha (10), Rashid Khan (19), Mohammad Shami (11), Noor Ahmad (27), Yash Dayal (21), Alzarri Joseph (23), Sai Sudharsan (28), Vijay Shankar (8)

---

### 📊 Admin — Career Stats
> IPL career statistics for all 22 players

![Admin Career Stats](screenshots/admin_career_stats.png)

**Columns:** Player, IPL Matches, IPL Runs, IPL Wickets, IPL Strike Rate

| Player | Team | Matches | Runs | Wickets | SR |
|--------|------|---------|------|---------|-----|
| Ruturaj Gaikwad | CSK | 80 | 2400 | 5 | 145.0 |
| Shubman Gill | GT | 80 | 2400 | 5 | 145.0 |
| MS Dhoni | CSK | 80 | 2400 | 5 | 145.0 |
| Ravindra Jadeja | CSK | 80 | 2400 | 80 | 145.0 |
| Rashid Khan | GT | 80 | 200 | 80 | 110.0 |
| Mohammad Shami | GT | 80 | 200 | 80 | 110.0 |
| Matheesha Pathirana | CSK | 80 | 200 | 80 | 110.0 |

---

### 🗓️ Admin — Matches
> Match #14 CSK vs GT at Narendra Modi Stadium — Status: LIVE

![Admin Matches](screenshots/admin_matches.png)

**Visible:**
- Match #14 | CSK vs GT | Narendra Modi Stadium, Ahmedabad
- Match Date: May 21, 2026
- Status dropdown: **Live** (editable inline)
- Season: 2025
- Filter sidebar: By status (All / Upcoming / Live / Completed / Abandoned), By season

---

## 🚀 Quick Start

### Windows
```batch
cd c:\gdgproject

# 1. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run migrations
python manage.py makemigrations accounts teams players matches insights predictions fantasy social
python manage.py migrate

# 4. Seed demo data (CSK vs GT match)
python seed_data.py

# 5. Start server
python manage.py runserver
```

> ⚠️ **Windows tip:** Always use `venv\Scripts\python.exe manage.py runserver` if you get `No module named` errors.

### Linux / Mac
```bash
cd /path/to/gdgproject
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations accounts teams players matches insights predictions fantasy social
python manage.py migrate
python seed_data.py
python manage.py runserver
```

---

## 🌐 URLs After Setup

| URL | Page |
|-----|------|
| `http://127.0.0.1:8000/` | Home |
| `http://127.0.0.1:8000/match/14/live/` | **Live Dashboard (Demo)** |
| `http://127.0.0.1:8000/players/` | Players List |
| `http://127.0.0.1:8000/fantasy/` | Fantasy Assistant |
| `http://127.0.0.1:8000/insights/` | AI Insights |
| `http://127.0.0.1:8000/admin/` | Admin Panel |

**Demo credentials:**
- Admin: `admin` / `admin123`
- User: `arjun` / `arjun123`

---

## 🔑 Environment Setup

Copy `.env.example` to `.env` and fill in your keys:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
GEMINI_API_KEY=your-gemini-api-key-here
CRICAPI_KEY=your-cricapi-key-here
```

- **Gemini API** (free) → [aistudio.google.com](https://aistudio.google.com/app/apikey)
- **CricAPI** (free tier) → [cricapi.com](https://cricapi.com)
- Without keys, the app uses rule-based Hinglish fallbacks automatically.

---

## 🏗️ Project Structure

```
fanpulse/
├── accounts/          # User auth, fan modes (Casual/Expert/Fantasy)
├── teams/             # IPL team data & season stats
├── players/           # Player profiles, form, career stats
├── matches/           # Live match, innings, over-by-over, WebSocket
├── insights/          # AI narrator, key battles, turning points
├── predictions/       # Win probability, momentum meter, pressure index
├── fantasy/           # AI fantasy team suggestions
├── social/            # Social post generator
├── api/               # Unified REST API (17 endpoints)
├── templates/         # HTML pages (Bootstrap 5 dark theme)
├── static/
│   ├── css/fanpulse.css
│   └── js/
│       ├── api.js         # API fetch helper
│       ├── charts.js      # Chart.js configurations
│       ├── dashboard.js   # Live dashboard controller
│       └── fanpulse.js    # Global utilities
├── screenshots/       # App screenshots (for README)
├── seed_data.py       # Demo data loader (CSK vs GT)
├── manage.py
└── requirements.txt
```

---

## 🔌 API Endpoints

### Match APIs
```
GET  /api/match/live/                     Live score, overs, batsmen
GET  /api/match/over-summary/             Last N overs breakdown
GET  /api/match/key-battles/              Batsman vs Bowler matchups
GET  /api/match/turning-points/           Match-changing moments
GET  /api/match/final-summary/            Post-match AI summary
```

### Prediction APIs
```
GET  /api/prediction/win-probability/     ML win % with history
GET  /api/match/momentum/                 Last 3 overs momentum score
GET  /api/match/pressure-index/           Batting/bowling pressure 0-100
```

### AI Insight APIs
```
GET  /api/insights/narrator/              Hinglish AI commentary
```

### Player APIs
```
GET  /api/player/<id>/smart-card/         Full player profile + impact
GET  /api/player/form/<id>/               Last 5 match form
GET  /api/player/search/?q=virat          Player search
GET  /api/player/compare/?p1=1&p2=2       Head-to-head compare
GET  /api/player/impact-score/            Match impact ranking
```

### Fantasy & User APIs
```
GET  /api/fantasy/suggestions/            AI team picks
PUT  /api/user/fan-mode/                  Switch Casual/Expert/Fantasy
POST /api/social/generate-post/           Generate social caption
```

---

## 🎯 MVP Features (All Built ✅)

| # | Feature | Description |
|---|---------|-------------|
| 1 | Live Match Dashboard | Real-time score, CRR, RRR, ball-by-ball |
| 2 | AI Match Narrator | Hinglish commentary via Gemini AI |
| 3 | Win Probability | ML-based real-time % with history chart |
| 4 | Momentum Meter | Last 3 overs visual score 0–100 |
| 5 | Pressure Index | Batting & bowling pressure gauge |
| 6 | Player Smart Cards | Impact score, form, career stats |
| 7 | Key Battle / Matchup | AI-predicted batsman vs bowler analysis |
| 8 | Turning Points | Match-changing moments timeline |
| 9 | Fantasy Assistant | AI Best XI with captain/VC/differentials |
| 10 | Final Match Summary | Post-match AI Hinglish report |
| 11 | Social Post Generator | Auto Twitter/WhatsApp/Instagram captions |
| 12 | Fan Mode | Casual 😊 / Expert 📊 / Fantasy 🏆 |

---

## 🧠 AI Logic Summary

### Win Probability Engine
```
Input  → target, current score, wickets, overs, RRR vs CRR
Formula → RRR base prob × wickets_quality × time_factor
Output → 0–100% per team, saved every over to DB
```

### Momentum Meter (0–100)
```
Score = (Runs in last 3 overs / 3 × 5) + (Boundaries × 3) − (Wickets × 10) + 20
```

### Pressure Index (0–100)
```
Batting  = (RRR − CRR) × 8  +  wickets_lost × 7  +  time_factor
Bowling  = (economy − 7.5) × 8  +  partnership × 0.4  +  wicket_drought × 0.6
```

### Impact Score (0–100)
```
Batsman  → runs × 0.4  +  SR_bonus  +  boundary_bonus
Bowler   → wickets × 14  +  economy_bonus  +  dot_balls × 0.5
AR       → batting × 0.55  +  bowling × 0.55
```

---

## 📊 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 4.2 + Django REST Framework 3.14 |
| Auth | JWT (`djangorestframework-simplejwt`) |
| Database | SQLite (dev) / PostgreSQL (prod) |
| AI | Google Gemini API (`gemini-pro`) |
| Real-time | Django Channels + WebSocket |
| Task Queue | Celery + Redis |
| Frontend | Bootstrap 5.3 (dark theme) |
| Charts | Chart.js 4.4 (Donut, Line, Bar) |
| Hosting | Railway / Render (free tier) |

---

## 👤 Fan Modes

| Mode | Icon | Description |
|------|------|-------------|
| **Casual** | 😊 | Simple Hinglish insights, emoji-rich, basic stats |
| **Expert** | 📊 | Deep analytics, advanced metrics, phase-wise breakdown |
| **Fantasy** | 🏆 | AI team picks, expected points, differential suggestions |

Switch mode live — insights and player cards change instantly.

---

## 🗃️ Admin Panel Guide

Visit `http://127.0.0.1:8000/admin/` → login with `admin` / `admin123`

| Section | What to do |
|---------|-----------|
| **Matches** | Add match, change Status to `live` or `completed` |
| **Players** | Toggle `is_playing_xi` ✅ for each team's XI |
| **Innings** | Add batting team, runs, wickets, overs, target |
| **Overs** | Add per-over data (runs, wickets, bowler) |
| **Key Battles** | Add batsman vs bowler matchup per match |
| **Turning Points** | Add key moments with win probability change |
| **Insights** | Review / edit AI-generated Hinglish insights |
| **Career Stats** | Add or edit IPL career stats per player |

---

## 🏏 Demo Data (seeded via `seed_data.py`)

| Data | Details |
|------|---------|
| Teams | 10 IPL teams — CSK, GT, MI, RCB, KKR, DC, PBKS, RR, SRH, LSG |
| Players | 22 players — Full CSK & GT squads |
| Match | #14 CSK vs GT @ Narendra Modi Stadium, Status: **LIVE** |
| Innings 1 | GT: 172/8 in 20 overs |
| Innings 2 | CSK: 124/3 in 14.2 overs (chasing 173) |
| Turning Points | 4 match-changing moments with win prob changes |
| Key Battles | Ruturaj vs Rashid Khan, Shubman vs Pathirana |
| Win Probability | History across 7 over snapshots |
| AI Insights | Pre-generated Hinglish narrator insight |
| Admin user | `admin` / `admin123` |
| Demo user | `arjun` / `arjun123` (fan_mode: expert) |

---

## 🚢 Deployment (Free)

### Railway.app
```bash
npm install -g @railway/cli
railway login
railway init
railway up
```

Set these environment variables on Railway:
```
SECRET_KEY=your-production-secret-key
DEBUG=False
GEMINI_API_KEY=your-key
ALLOWED_HOSTS=your-app.railway.app
```

---

## 🛠️ Common Commands

```batch
# Always activate venv first (Windows)
venv\Scripts\activate

# Run server
python manage.py runserver

# Make & apply migrations after model changes
python manage.py makemigrations
python manage.py migrate

# Reseed demo data
python seed_data.py

# Create superuser
python manage.py createsuperuser

# Django shell
python manage.py shell
```

---

## 🧪 Quick API Tests (paste in browser or Postman)

```
GET http://127.0.0.1:8000/api/match/live/?match=14
GET http://127.0.0.1:8000/api/prediction/win-probability/?match=14
GET http://127.0.0.1:8000/api/insights/narrator/?match=14&mode=casual
GET http://127.0.0.1:8000/api/match/momentum/?match=14
GET http://127.0.0.1:8000/api/match/pressure-index/?match=14
GET http://127.0.0.1:8000/api/player/1/smart-card/?mode=expert
GET http://127.0.0.1:8000/api/fantasy/suggestions/?match=14
GET http://127.0.0.1:8000/api/player/search/?q=ruturaj
GET http://127.0.0.1:8000/api/match/key-battles/?match=14
GET http://127.0.0.1:8000/api/match/turning-points/?match=14
```

---

## 🎤 Hackathon Pitch

> *"50 crore IPL fans. Zero good cricket analytics in Hinglish.*
> *FanPulse AI bridges that gap — win probability, momentum meter, AI narrator,*
> *player smart cards — sab kuch ek jagah, real-time.*
> *Complex data. Simple insights. Fan-first."*

---

## 📄 License

MIT License — Free to use for educational and hackathon purposes.

---

**Built with ❤️ for cricket fans | Powered by Django + Gemini AI | IPL 2025**
