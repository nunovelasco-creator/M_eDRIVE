#!/usr/bin/env python3
import hashlib
import json
import shutil
import sys
import tarfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
up = Path(sys.argv[1]).resolve()
spec = json.loads((root / "apps/edrive/app.json").read_text())
assert spec["id"] == "edrive" and spec["title"] == "M_edrive" and spec["version"] == "2.11.26"
out = root / "release"
out.mkdir(exist_ok=True)
pkg = out / "edrive@2.11.26.tgz"
icon = out / "edrive.png"
shutil.copyfile(up / "dist" / pkg.name, pkg)
shutil.copyfile(root / "apps/edrive/icon.png", icon)
with tarfile.open(pkg, "r:gz") as a:
    names = set(a.getnames())
    assert not any("oap-sdk" in n for n in names)
    assert {"package/javascript/m-offset.js", "package/LICENSE", "package/rhmiData/application.json", "package/package.json"} <= names
    manifest = json.load(a.extractfile("package/package.json"))
    assert manifest["name"] == "edrive" and manifest["version"] == "2.11.26"
    assert manifest["mguAppStartType"] == "autostart"
    expected_icon = icon.read_bytes()
    assert hashlib.sha256(expected_icon).hexdigest() == "8b03a3f722d35672ebfd8e376a9b39d706bdea722455b81a7df907d29a122985"
    assert a.extractfile("package/rhmiData/variantGroups/Common/images/edrive_icon.png").read() == expected_icon
    widget_icons = [n for n in names if n.endswith("/edrive_widget_icon.png")]
    assert widget_icons and all(a.extractfile(n).read() == expected_icon for n in widget_icons)
    runtime = json.load(a.extractfile("package/javascript/kit/app-spec.json"))
    for key in ("mSocOffset", "mSohOffset"):
        item = next(x for x in runtime["settings"] if x["key"] == key)
        assert item["default"] == 0 and item["steps"] == list(range(-20,21))
    assert runtime["title"] == "M_edrive"
    assert a.extractfile("package/javascript/m-offset.js").read() == (root / "apps/edrive/m-offset.js").read_bytes()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
url = "https://github.com/nunovelasco-creator/M_eDRIVE/releases/download/v2.11.26/"
entry = {"id":"edrive","kind":"app","title":"M_edrive","version":"2.11.26",
         "description":spec["description"]+" | HV SOC/SOH display offsets. Experimental; test parked.",
         "author":"cauliflowermossgrape and contributors; M_edrive adaptation by nunovelasco-creator",
         "requires":{"idrive7-renderd":"2.1.19"},"mguHmi":spec["mguHmi"],"uninstallable":True,
         "texts":spec.get("texts",{}),
         "artifact":{"name":pkg.name,"size":pkg.stat().st_size,"sha256":sha(pkg),"url":url+"edrive%402.11.26.tgz"},
         "icon":url+icon.name,"iconSha256":sha(icon)}
(out / "catalog.json").write_text(json.dumps({"schema":2,"components":[entry]},indent=2,ensure_ascii=False)+"\n")
print("SDK-free package and catalog verified")
