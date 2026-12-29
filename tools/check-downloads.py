"""Compare the wizard catalog with the same OTA manifests that Manager reads."""
from datetime import date
import json
from pathlib import Path
import re

assets = Path(__file__).resolve().parents[1] / "pages/assets"
catalog = json.loads((assets / "devices.json").read_text())
manifests = {}
for path in (assets / "manifests").glob("*.json"):
    entry = json.loads(path.read_text())
    url = entry["download_url"]
    if url in manifests:
        raise SystemExit(f"Duplicate manifest URL in {path.name}")
    manifests[url] = entry

for device in catalog["devices"]:
    date.fromisoformat(device["published"])
    lines = device.get("kernel_lines")
    if device["codename"] == "a23xq" and not lines:
        raise SystemExit("The A23 catalog must distinguish vendor stacks")
    if lines is not None and sum(line["available"] is True for line in lines) != 1:
        raise SystemExit(f"Expected one public kernel line for {device['codename']}")
    for variant in device["files"].values():
        for file in variant if isinstance(variant, list) else [variant]:
            url = file["url"]
            manifest = manifests.pop(url, None)
            prefix = f"https://github.com/{device['repo']}/releases/download/{device['release']}/"
            if (not manifest or url != prefix + file["filename"]
                    or manifest["version"] != device["release"].removeprefix("v")
                    or not re.fullmatch(r"[a-f0-9]{64}", file["sha256"])
                    or manifest["sha256"] != file["sha256"]):
                raise SystemExit(f"Release or manifest mismatch for {url}")

if manifests:
    raise SystemExit(f"Unlisted OTA downloads: {list(manifests)}")
print("All wizard downloads match their OTA manifests.")
