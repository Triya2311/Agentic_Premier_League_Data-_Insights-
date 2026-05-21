/* ============================================
   FanPulse AI — Global JS utilities
   ============================================ */

// Fan mode (global, outside dashboard)
function setFanMode(mode) {
    localStorage.setItem('fanMode', mode);
    document.querySelectorAll('.fp-mode-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    const activeBtn = document.querySelector(`.fp-mode-btn[onclick*="${mode}"]`);
    if (activeBtn) activeBtn.classList.add('active');

    // If logged in, update via API
    if (document.cookie.includes('sessionid')) {
        API.setFanMode(mode).catch(() => {});
    }
}

// Initialize fan mode from localStorage on page load
document.addEventListener('DOMContentLoaded', () => {
    const saved = localStorage.getItem('fanMode') || 'casual';
    const btn = document.querySelector(`.fp-mode-btn[onclick*="${saved}"]`);
    if (btn) {
        document.querySelectorAll('.fp-mode-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
    }
});
