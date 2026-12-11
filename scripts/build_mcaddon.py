#!/usr/bin/env python3
"""Build The ZULFIQAR Add-On as a Minecraft Bedrock .mcaddon archive."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
PACKS = ("behavior_pack", "resource_pack")
OUTPUT = ROOT / "dist" / "The-ZULFIQAR-Add-On.mcaddon"


def validate_json_files() -> None:
    files = sorted(ROOT.glob("behavior_pack/**/*.json")) + sorted(ROOT.glob("resource_pack/**/*.json"))
    if not files:
        raise SystemExit("No pack JSON files found.")
    for path in files:
        with path.open(encoding="utf-8") as handle:
            json.load(handle)
        print(f"Validated: {path.relative_to(ROOT)}")


def validate_pack_link() -> None:
    behavior = json.loads((ROOT / "behavior_pack/manifest.json").read_text(encoding="utf-8"))
    resource = json.loads((ROOT / "resource_pack/manifest.json").read_text(encoding="utf-8"))
    behavior_uuid = behavior["header"]["uuid"]
    resource_uuid = resource["header"]["uuid"]
    behavior_dependencies = {entry["uuid"] for entry in behavior.get("dependencies", [])}
    resource_dependencies = {entry["uuid"] for entry in resource.get("dependencies", [])}
    if resource_uuid not in behavior_dependencies:
        raise SystemExit("Behavior Pack dependency does not match the Resource Pack UUID.")
    if behavior_uuid not in resource_dependencies:
        raise SystemExit("Resource Pack dependency does not match the Behavior Pack UUID.")


def build() -> None:
    for pack in PACKS:
        if not (ROOT / pack / "manifest.json").is_file():
            raise SystemExit(f"Missing required file: {pack}/manifest.json")
    validate_json_files()
    validate_pack_link()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED) as archive:
        for pack in PACKS:
            for path in sorted((ROOT / pack).rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(ROOT))
    print(f"Built: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    try:
        build()
    except (OSError, KeyError, json.JSONDecodeError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        raise SystemExit(1)
