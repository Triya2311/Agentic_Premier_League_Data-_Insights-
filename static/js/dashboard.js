/* ============================================
   FanPulse AI — Live Dashboard Controller
   Handles all real-time data updates
   ============================================ */

let charts = {};
let pollInterval = null;
let fanMode = localStorage.getItem('fanMode') || 'casual';

async function initDashboard(matchId) {
    // Init charts
    charts.winDonut = FPCharts.createWinProbDonut('winProbDonut', TEAM1_COLOR, TEAM2_COLOR);
    charts.winHistory = FPCharts.createWinProbHistory('winProbHistory', TEAM1_COLOR, TEAM2_COLOR);
    charts.momentum = FPCharts.createMomentum('momentumChart', TEAM1_COLOR, TEAM2_COLOR);
    charts.pressure = FPCharts.createPressureGauge('pressureGauge', 50);

    // Initial data load (all in parallel)
    await Promise.allSettled([
        loadLiveScore(matchId),
        loadWinProbability(matchId),
        loadMomentum(matchId),
        loadPressure(matchId),
        loadNarrator(matchId),
        loadOverSummary(matchId),
        loadKeyBattles(matchId),
        loadTurningPoints(matchId),
    ]);

    // Start polling every 15 seconds
    pollInterval = setInterval(() => refreshAll(matchId), 15000);
}

async function refreshAll(matchId) {
    await Promise.allSettled([
        loadLiveScore(matchId),
        loadWinProbability(matchId),
        loadMomentum(matchId),
        loadPressure(matchId),
        loadNarrator(matchId),
        loadOverSummary(matchId),
    ]);
}

/* ── Live Score ──────────────────────────── */
async function loadLiveScore(matchId) {
    try {
        const data = await API.liveMatch(matchId);
        const innings = data.innings_data || [];

        innings.forEach(inn => {
            const score = `${inn.total_runs}/${inn.wickets}`;
            const detail = `(${inn.overs_completed} Ovs)`;
            const isTeam1 = inn.batting_team_name === TEAM1;
            const el = document.getElementById(isTeam1 ? 'team1-score' : 'team2-score');
            if (el) el.innerHTML = `${score}<div style="font-size:0.8rem;color:#888;font-weight:400">${detail}</div>`;

            if (!inn.is_completed) {
                setEl('crr-display', inn.current_run_rate?.toFixed(2) || '—');
                setEl('rrr-display', inn.required_run_rate?.toFixed(2) || '—');
                setEl('overs-display', inn.overs_completed || '—');
                setEl('overs-left', ((20 - parseFloat(inn.overs_completed)) || 0).toFixed(1));
                setEl('bottom-crr', inn.current_run_rate?.toFixed(2) || '—');
            }
        });

        // Last over balls
        if (data.last_over) {
            renderLastOverBalls(data.last_over);
        }
    } catch (e) {
        console.warn('Live score error:', e.message);
    }
}

function renderLastOverBalls(over) {
    const container = document.getElementById('last-over-balls');
    if (!container) return;

    const balls = over.balls || [];
    container.innerHTML = balls.map(b => {
        let cls = 'ball-other';
        let display = b.display || b.runs;
        if (b.is_wicket) { cls = 'ball-w'; display = 'W'; }
        else if (b.is_six) { cls = 'ball-6'; display = '6'; }
        else if (b.is_four) { cls = 'ball-4'; display = '4'; }
        else if (b.is_wide) { cls = 'ball-wide'; display = 'Wd'; }
        else if (b.runs === 0) { cls = 'ball-0'; display = '•'; }
        return `<div class="ball-dot ${cls}">${display}</div>`;
    }).join('');
}

/* ── Win Probability ──────────────────────── */
async function loadWinProbability(matchId) {
    try {
        const data = await API.winProbability(matchId);
        if (!data.team1) return;

        setEl('team1-prob', data.team1.probability + '%');
        setEl('team2-prob', data.team2.probability + '%');
        setEl('win-key-factor', data.key_factor || '');

        FPCharts.updateWinProb(charts.winDonut, data.team1.probability, data.team2.probability);

        if (data.history?.length) {
            data.history.forEach(h => {
                FPCharts.pushHistory(charts.winHistory, 'Over ' + h.over, h.team1, h.team2);
            });
            charts.winHistory?.update();
        }
    } catch (e) {
        console.warn('Win prob error:', e.message);
    }
}

/* ── Momentum ─────────────────────────────── */
async function loadMomentum(matchId) {
    try {
        const data = await API.momentum(matchId);
        const m = data.momentum || {};

        const t1key = Object.keys(m)[0];
        const t2key = Object.keys(m)[1];

        if (t1key && m[t1key]) {
            const t1 = m[t1key];
            setEl('momentum-t1-score', t1.momentum_score);
            setEl('momentum-t1-label', t1.label);
            setBar('momentum-t1-bar', t1.momentum_score);
        }
        if (t2key && m[t2key]) {
            const t2 = m[t2key];
            setEl('momentum-t2-score', t2.momentum_score);
            setEl('momentum-t2-label', t2.label);
            setBar('momentum-t2-bar', t2.momentum_score);
        }

        if (data.history?.length) {
            const last10 = data.history.slice(-10);
            last10.forEach(h => {
                FPCharts.pushHistory(charts.momentum, 'Ov ' + h.over, h.team1, h.team2);
            });
            charts.momentum?.update();
        }
    } catch (e) {
        console.warn('Momentum error:', e.message);
    }
}

/* ── Pressure Index ───────────────────────── */
async function loadPressure(matchId) {
    try {
        const data = await API.pressure(matchId);
        const bat = data.batting_pressure;
        const bowl = data.bowling_pressure;

        if (bat) {
            setEl('bat-pressure-label', bat.label);
            setEl('bat-pressure-val', bat.score + '/100');
            setBar('bat-pressure-bar', bat.score);
            const bar = document.getElementById('bat-pressure-bar');
            if (bar) bar.style.background = bat.color;
        }
        if (bowl) {
            setEl('bowl-pressure-label', bowl.label);
            setEl('bowl-pressure-val', bowl.score + '/100');
            setBar('bowl-pressure-bar', bowl.score);
            const bar = document.getElementById('bowl-pressure-bar');
            if (bar) bar.style.background = bowl.color;
        }

        // Recreate gauge with new pressure
        if (bat && document.getElementById('pressureGauge')) {
            charts.pressure?.destroy();
            charts.pressure = FPCharts.createPressureGauge('pressureGauge', bat.score);
        }
    } catch (e) {
        console.warn('Pressure error:', e.message);
    }
}

/* ── AI Narrator ──────────────────────────── */
async function loadNarrator(matchId) {
    const spinner = document.getElementById('narrator-spinner');
    if (spinner) spinner.style.display = 'inline-block';

    try {
        const data = await API.narrator(matchId, fanMode);
        const insight = data.insight || data.casual || '';

        const el = document.getElementById('narrator-text');
        if (el) {
            el.style.opacity = '0';
            setTimeout(() => {
                el.textContent = insight;
                el.style.opacity = '1';
                el.style.transition = 'opacity 0.5s';
            }, 200);
        }

        const timeEl = document.getElementById('narrator-time');
        if (timeEl) timeEl.textContent = 'Just now';
    } catch (e) {
        console.warn('Narrator error:', e.message);
        setEl('narrator-text', 'AI narrator loading ho raha hai...');
    } finally {
        if (spinner) spinner.style.display = 'none';
    }
}

/* ── Over Summary ─────────────────────────── */
async function loadOverSummary(matchId) {
    try {
        const data = await API.overSummary(matchId, 5);
        const overs = data.overs || [];
        const tbody = document.getElementById('over-summary-body');
        if (!tbody) return;

        if (!overs.length) {
            tbody.innerHTML = '<tr><td colspan="5" class="text-center text-muted">No over data yet</td></tr>';
            return;
        }

        tbody.innerHTML = overs.map(over => {
            const runColor = over.runs >= 15 ? 'text-danger' : over.runs >= 10 ? 'text-warning' : '';
            const wktBadge = over.wickets > 0 ? `<span class="badge bg-danger ms-1">${over.wickets}W</span>` : '';
            return `<tr>
                <td class="fw-bold">${over.over_number}</td>
                <td class="text-center ${runColor} fw-bold">${over.runs}${wktBadge}</td>
                <td class="text-center">${over.wickets}</td>
                <td class="text-center">${over.extras}</td>
                <td class="text-muted small">${over.ai_summary || '—'}</td>
            </tr>`;
        }).join('');
    } catch (e) {
        console.warn('Over summary error:', e.message);
    }
}

/* ── Key Battles ──────────────────────────── */
async function loadKeyBattles(matchId) {
    try {
        const data = await API.keyBattles(matchId);
        const battles = data.key_battles || [];
        const container = document.getElementById('key-battles-container');
        if (!container) return;

        if (!battles.length) {
            container.innerHTML = '<p class="text-muted text-center">Admin panel me key battles set karo!</p>';
            return;
        }

        container.innerHTML = battles.map(b => {
            const advColor = b.advantage === 'batsman' ? '#00aa44' : b.advantage === 'bowler' ? '#cc2200' : '#888';
            return `
            <div class="d-flex align-items-center gap-2 mb-3 p-2 rounded" style="background:#0d0d20;">
                <div class="text-center" style="width:80px;">
                    <div style="width:40px; height:40px; background:#1a2a1a; border-radius:50%; display:flex; align-items:center; justify-content:center; margin:0 auto; font-size:1.2rem;">🏏</div>
                    <div class="small fw-bold mt-1">${b.batsman_name}</div>
                    <div class="badge bg-secondary" style="font-size:0.6rem">${b.batsman_team}</div>
                </div>
                <div class="flex-grow-1 text-center">
                    <div class="text-muted small mb-1">${b.context}</div>
                    <div class="fw-bold text-warning">VS</div>
                    <div class="small text-muted mt-1">${b.ai_prediction}</div>
                    <span class="badge mt-1" style="background:${advColor}; font-size:0.65rem">
                        ${b.advantage === 'balanced' ? '⚖️ Balanced' : b.advantage === 'batsman' ? '🏏 Bat Favored' : '🎳 Bowl Favored'}
                    </span>
                </div>
                <div class="text-center" style="width:80px;">
                    <div style="width:40px; height:40px; background:#2a1a0a; border-radius:50%; display:flex; align-items:center; justify-content:center; margin:0 auto; font-size:1.2rem;">🎳</div>
                    <div class="small fw-bold mt-1">${b.bowler_name}</div>
                    <div class="badge bg-secondary" style="font-size:0.6rem">${b.bowler_team}</div>
                </div>
            </div>`;
        }).join('');
    } catch (e) {
        container.innerHTML = '<p class="text-muted text-center small">Key battles data nahi mila.</p>';
    }
}

/* ── Turning Points ───────────────────────── */
async function loadTurningPoints(matchId) {
    try {
        const data = await API.turningPoints(matchId);
        const points = data.turning_points || [];
        const container = document.getElementById('turning-points-container');
        if (!container) return;

        if (!points.length) {
            container.innerHTML = '<p class="text-muted text-center small">Match ke bade moments yahan dikhenge!</p>';
            return;
        }

        container.innerHTML = points.slice(-5).reverse().map(tp => {
            const cls = tp.impact === 'positive' ? 'tp-positive' : 'tp-negative';
            const icon = tp.impact === 'positive' ? '📈' : '📉';
            const probChange = tp.win_prob_change > 0 ? `+${tp.win_prob_change}%` : `${tp.win_prob_change}%`;
            return `
            <div class="turning-point-item ${cls}">
                <div class="d-flex justify-content-between align-items-start">
                    <div>
                        <span class="badge bg-secondary me-1">Over ${tp.over_number}</span>
                        <small class="fw-bold">${tp.description}</small>
                    </div>
                    <div class="text-end ms-2">
                        <div class="${tp.impact === 'positive' ? 'text-success' : 'text-danger'} small fw-bold">
                            ${icon} ${probChange}
                        </div>
                        <div class="text-muted" style="font-size:0.65rem">${tp.team_name}</div>
                    </div>
                </div>
            </div>`;
        }).join('');
    } catch (e) {
        console.warn('Turning points error:', e.message);
    }
}

/* ── Utility helpers ──────────────────────── */
function setEl(id, value) {
    const el = document.getElementById(id);
    if (el) el.textContent = value;
}

function setBar(id, pct) {
    const el = document.getElementById(id);
    if (el) el.style.width = Math.min(100, Math.max(0, pct)) + '%';
}

/* ── Fan Mode ─────────────────────────────── */
function setFanMode(mode) {
    fanMode = mode;
    localStorage.setItem('fanMode', mode);
    document.querySelectorAll('.fp-mode-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll(`.fp-mode-btn[onclick*="${mode}"]`).forEach(btn => btn.classList.add('active'));

    const matchId = document.getElementById('match-id')?.value;
    if (matchId) loadNarrator(matchId);
}
