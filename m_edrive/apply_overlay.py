#!/usr/bin/env python3
"""Apply a minimal display-only overlay to the pinned upstream eDrive.
Run from the root of the imported idrive7-apps tree:
    python m_edrive/apply_overlay.py /path/to/approved/icon.png
"""
import json
from pathlib import Path
import shutil
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "apps" / "edrive"
PIN = "f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80"
if len(sys.argv) != 2:
    raise SystemExit("Pass the approved 140x140 PNG icon.")
icon = Path(sys.argv[1]).resolve()
png = icon.read_bytes()
if png[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", png[16:24]) != (140, 140):
    raise SystemExit("Expected a 140x140 PNG.")
spec_path = APP / "app.json"
spec = json.loads(spec_path.read_text(encoding="utf-8"))
if spec.get("id") != "edrive" or spec.get("version") != "2.11.24":
    raise SystemExit("Unexpected upstream eDrive version; do not apply without reviewing.")
def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit("Unexpected upstream source: " + old[:120])
    return text.replace(old, new, 1)

main_path = APP / "main.js"
live_path = APP / "live.js"
main = main_path.read_text(encoding="utf-8")
live = live_path.read_text(encoding="utf-8")
helper = """        // M_eDRIVE: presentation only; never feed adjusted values to control or learning.
        const displayOffset = (key, value) => {
            if (!G.isNum(value)) return value;
            const delta = Number(settings.get(key) || 0);
            return Math.max(0, Math.min(100, value + (Number.isFinite(delta) ? delta : 0)));
        };
"""
main = replace_once(main, "        /* ---------- persisted state: SOH,", helper + "        /* ---------- persisted state: SOH,")
main = replace_once(main, "            G.panel(cv, t, 768, 44, 380, 468, 'Charge');\n            battery(cv, t, 796, 101, 300, 106, d.soc);\n            const ss = G.isNum(d.soc) ? G.fmt(d.soc, 0) : '--';", """            const shownSoc = displayOffset('mSocOffset', d.soc);
            G.panel(cv, t, 768, 44, 380, 468, settings.get('mSocOffset') ? 'Charge (adj.)' : 'Charge');
            battery(cv, t, 796, 101, 300, 106, shownSoc);
            const ss = G.isNum(shownSoc) ? G.fmt(shownSoc, 0) : '--';""")
main = replace_once(main, "            const soh = d.soh, kwh = newKwh();", "            const soh = d.soh, kwh = newKwh();\n            const shownSoh = displayOffset('mSohOffset', soh);")
main = replace_once(main, "G.panel(cv, t, x, y, w, h, 'Battery health').h", "G.panel(cv, t, x, y, w, h, settings.get('mSohOffset') ? 'Battery health (adj.)' : 'Battery health').h")
if main.count("G.fmt(soh, 0)") != 2:
    raise SystemExit("Unexpected health display sites.")
main = main.replace("G.fmt(soh, 0)", "G.fmt(shownSoh, 0)")
live = replace_once(live, "    const L = sh.live;", """    const L = sh.live;
    // M_eDRIVE display calibration, leaving raw signals and energy calculation intact.
    const shownSoc = (v) => {
        if (!G.isNum(v)) return v;
        const delta = Number(settings.get('mSocOffset') || 0);
        return Math.max(0, Math.min(100, v + (Number.isFinite(delta) ? delta : 0)));
    };""")
live = replace_once(live, "cv.text('Charge', r, 112", "cv.text(settings.get('mSocOffset') ? 'Charge (adj.)' : 'Charge', r, 112")
live = replace_once(live, "G.fmt(d.soc, 1) : '--', r - pc - 6", "G.fmt(shownSoc(d.soc), 1) : '--', r - pc - 6")
live = replace_once(live, "Title: [on ? 'eDrive' : '', 'Text']", "Title: [on ? 'M_eDRIVE' : '', 'Text']")
live = replace_once(live, "G.fmt(d.soc, 0) + ' %' : '-- %'", "G.fmt(shownSoc(d.soc), 0) + (settings.get('mSocOffset') ? ' %*' : ' %') : '-- %'")
live = replace_once(live, "G.fmt(d.soc, 0) : '--', x1 - pc - F(4)", "G.fmt(shownSoc(d.soc), 0) : '--', x1 - pc - F(4)")
live = replace_once(live, "const pc = cv.text('%', x1, ky,", "const pc = cv.text(settings.get('mSocOffset') ? '%*' : '%', x1, ky,")
# Keep upstream package ID and runtime contract; this variant replaces eDrive.
spec["title"] = "M_eDRIVE"
for loc in spec.get("texts", {}).values():
    if "title" in loc:
        loc["title"] = "M_eDRIVE"
for screen in spec.get("screens", []):
    if screen.get("title") == "eDrive":
        screen["title"] = "M_eDRIVE"
if spec.get("startWidget", {}).get("name") == "eDrive":
    spec["startWidget"]["name"] = "M_eDRIVE"
for key, label in [("mSohOffset", "HV SOH display offset"), ("mSocOffset", "HV SOC display offset")]:
    if any(s.get("key") == key for s in spec["settings"]):
        raise SystemExit("Overlay already applied.")
    spec["settings"].append({"key": key, "label": label, "type": "number", "unit": "pp", "default": 0, "steps": list(range(-20, 21)), "when": {"hybrid": ["auto", "yes", "bev"]}})
# All guards run before any original file is modified.
spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
main_path.write_text(main, encoding="utf-8")
live_path.write_text(live, encoding="utf-8")
if icon != (APP / "icon.png").resolve():
    shutil.copyfile(icon, APP / "icon.png")
print("M_eDRIVE overlay applied. Run original tests and build before release.")
