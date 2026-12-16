#!/usr/bin/env python3
"""Build a Store package from the pinned upstream kit, without BMW SDK."""
import hashlib
import json
import shutil
import sys
import tarfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
upstream = Path(sys.argv[1]).resolve()
app = upstream / "apps/edrive"
shutil.copytree(root / "apps/edrive", app, dirs_exist_ok=True)
build = upstream / "kit/tools/build.py"
s = build.read_text(encoding="utf-8")
def once(old, new):
    global s
    if s.count(old) != 1:
        raise RuntimeError("Unexpected upstream builder: " + old)
    s = s.replace(old, new)
once("def build(app_id, language='en', preview_only=False):",
     "def build(app_id, language='en', preview_only=False, store_no_sdk=False):")
once("if not preview_only and not all(os.path.isfile",
     "if not preview_only and not store_no_sdk and not all(os.path.isfile")
once("    shutil.copy(os.path.join(SDK, 'index.js'), os.path.join(src, 'node_modules', 'oap-sdk', 'index.js'))\n    shutil.copy(os.path.join(SDK, 'package.json'), os.path.join(src, 'node_modules', 'oap-sdk', 'package.json'))",
     "    if store_no_sdk:\n        shutil.rmtree(os.path.join(src, 'node_modules'))\n        shutil.copy(os.path.join(ROOT, 'LICENSE'), os.path.join(src, 'LICENSE'))\n        pkg['license'] = 'MIT'\n        json.dump(pkg, open(os.path.join(src, 'package.json'), 'w', encoding='utf-8'), indent=2)\n    else:\n        shutil.copy(os.path.join(SDK, 'index.js'), os.path.join(src, 'node_modules', 'oap-sdk', 'index.js'))\n        shutil.copy(os.path.join(SDK, 'package.json'), os.path.join(src, 'node_modules', 'oap-sdk', 'package.json'))")
once("    parser.add_argument('apps', nargs='*')",
     "    parser.add_argument('--store-no-sdk', action='store_true')\n    parser.add_argument('apps', nargs='*')")
once("build(i, args.language, preview_only=args.preview_only)",
     "build(i, args.language, preview_only=args.preview_only, store_no_sdk=args.store_no_sdk)")
build.write_text(s, encoding="utf-8")
