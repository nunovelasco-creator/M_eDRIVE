'use strict';
// Display calibration only. Never feed into diagnostic readings, driving-mode control or stored history.
function correctedPercent(raw, offset) {
    if (typeof raw !== 'number' || !isFinite(raw)) return raw;
    // Imported or legacy settings can contain a signed numeric string.
    if (typeof offset === 'string' && /^[+-]?\d+(?:\.\d+)?$/.test(offset.trim())) offset = Number(offset);
    if (typeof offset !== 'number' || !isFinite(offset) || offset === 0) return raw;
    return Math.max(0, Math.min(100, raw + Math.max(-20, Math.min(20, offset))));
}
function displayPercentText(raw, offset) {
    const n = correctedPercent(raw, offset);
    return typeof n === 'number' && isFinite(n) ? n.toFixed(1) + ' %' : '--';
}
module.exports = { correctedPercent, displayPercentText };
