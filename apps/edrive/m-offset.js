'use strict';
// Display calibration only. Never feed into diagnostic readings, driving-mode control or stored history.
function correctedPercent(raw, offset) {
    if (typeof raw !== 'number' || !isFinite(raw)) return raw;
    if (typeof offset !== 'number' || !isFinite(offset) || offset === 0) return raw;
    return Math.max(0, Math.min(100, raw + Math.max(-20, Math.min(20, offset))));
}
module.exports = { correctedPercent };
