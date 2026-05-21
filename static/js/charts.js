/* ============================================
   FanPulse AI — Chart.js Chart Configurations
   ============================================ */

const FPCharts = {};

/* ── Win Probability Donut ──────────────── */
FPCharts.createWinProbDonut = (canvasId, team1Color, team2Color) => {
    const ctx = document.getElementById(canvasId)?.getContext('2d');
    if (!ctx) return null;

    const chart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Team 1', 'Team 2'],
            datasets: [{
                data: [50, 50],
                backgroundColor: [team1Color, team2Color],
                borderWidth: 0,
                hoverOffset: 4,
            }]
        },
        options: {
            responsive: true,
            cutout: '72%',
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: ctx => `${ctx.label}: ${ctx.parsed}%`
                    }
                }
            },
            animation: { animateRotate: true, duration: 800 }
        }
    });

    // Center text plugin
    const centerPlugin = {
        id: 'centerText',
        afterDraw(chart) {
            const { ctx, chartArea } = chart;
            const data = chart.data.datasets[0].data;
            const cx = (chartArea.left + chartArea.right) / 2;
            const cy = (chartArea.top + chartArea.bottom) / 2;

            ctx.save();
            ctx.font = 'bold 18px Inter';
            ctx.fillStyle = chart.data.datasets[0].backgroundColor[0];
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(`${data[0]}%`, cx, cy);
            ctx.restore();
        }
    };
    Chart.register(centerPlugin);
    return chart;
};

/* ── Win Probability History Line ─────── */
FPCharts.createWinProbHistory = (canvasId, team1Color, team2Color) => {
    const ctx = document.getElementById(canvasId)?.getContext('2d');
    if (!ctx) return null;

    return new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [
                {
                    label: 'Team 1',
                    data: [],
                    borderColor: team1Color,
                    backgroundColor: team1Color + '20',
                    fill: true,
                    tension: 0.4,
                    pointRadius: 3,
                    borderWidth: 2,
                },
                {
                    label: 'Team 2',
                    data: [],
                    borderColor: team2Color,
                    backgroundColor: team2Color + '20',
                    fill: true,
                    tension: 0.4,
                    pointRadius: 3,
                    borderWidth: 2,
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    min: 0, max: 100,
                    grid: { color: 'rgba(255,255,255,0.05)' },
                    ticks: { color: '#888', font: { size: 10 }, callback: v => v + '%' },
                },
                x: {
                    grid: { color: 'rgba(255,255,255,0.05)' },
                    ticks: { color: '#888', font: { size: 10 } },
                }
            },
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: ctx => `${ctx.dataset.label}: ${ctx.parsed.y.toFixed(1)}%`
                    }
                }
            },
            animation: { duration: 500 }
        }
    });
};

/* ── Momentum Line Chart ──────────────── */
FPCharts.createMomentum = (canvasId, team1Color, team2Color) => {
    const ctx = document.getElementById(canvasId)?.getContext('2d');
    if (!ctx) return null;

    return new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [
                {
                    label: 'Team 1',
                    data: [],
                    borderColor: team1Color,
                    backgroundColor: team1Color + '15',
                    fill: true,
                    tension: 0.4,
                    pointRadius: 4,
                    borderWidth: 2,
                },
                {
                    label: 'Team 2',
                    data: [],
                    borderColor: team2Color,
                    backgroundColor: team2Color + '15',
                    fill: true,
                    tension: 0.4,
                    pointRadius: 4,
                    borderWidth: 2,
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    min: 0, max: 100,
                    grid: { color: 'rgba(255,255,255,0.05)' },
                    ticks: { color: '#888', font: { size: 10 } },
                },
                x: {
                    grid: { display: false },
                    ticks: { color: '#888', font: { size: 10 } },
                }
            },
            plugins: { legend: { display: false } },
            animation: { duration: 600 }
        }
    });
};

/* ── Pressure Gauge ────────────────────── */
FPCharts.createPressureGauge = (canvasId, score = 50) => {
    const ctx = document.getElementById(canvasId)?.getContext('2d');
    if (!ctx) return null;

    const getColor = (s) => {
        if (s >= 80) return '#FF4444';
        if (s >= 60) return '#FF8C00';
        if (s >= 40) return '#FFD700';
        return '#44BB44';
    };

    return new Chart(ctx, {
        type: 'doughnut',
        data: {
            datasets: [{
                data: [score, 100 - score],
                backgroundColor: [getColor(score), '#1a1a2e'],
                borderWidth: 0,
                circumference: 180,
                rotation: -90,
            }]
        },
        options: {
            responsive: true,
            cutout: '70%',
            plugins: {
                legend: { display: false },
                tooltip: { enabled: false },
            },
            animation: { duration: 800 }
        }
    });
};

/* ── Update helpers ───────────────────── */
FPCharts.updateWinProb = (chart, t1, t2) => {
    if (!chart) return;
    chart.data.datasets[0].data = [t1, t2];
    chart.update();
};

FPCharts.pushHistory = (chart, label, t1val, t2val, maxPoints = 20) => {
    if (!chart) return;
    chart.data.labels.push(label);
    chart.data.datasets[0].data.push(t1val);
    chart.data.datasets[1].data.push(t2val);
    if (chart.data.labels.length > maxPoints) {
        chart.data.labels.shift();
        chart.data.datasets.forEach(ds => ds.data.shift());
    }
    chart.update();
};
