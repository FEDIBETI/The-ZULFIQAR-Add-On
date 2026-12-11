#!/usr/bin/env python3
"""Validate and build The ZULFIQAR Add-On for Minecraft Bedrock Edition."""

from __future__ import annotations

import argparse
import json
import sys
from io import BytesIO
from pathlib import Path
from uuid import UUID
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PACKS = ("behavior_pack", "resource_pack")
OUTPUT = ROOT / "dist" / "The-ZULFIQAR-Add-On.mcaddon"
ITEM_ID = "fedibeti:zulfiqar"
TEXTURE_KEY = "zulfiqar"
TEXTURE_PATH = "textures/items/zulfiqar.png"
LANGUAGE_KEY = f"item.{ITEM_ID}=ZULFIQAR"
FIXED_ZIP_TIME = (2020, 1, 1, 0, 0, 0)


class BuildError(Exception):
    """Raised when the project cannot be validated or packaged."""


def read_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise BuildError(f"Invalid or unreadable JSON: {path}: {error}") from error
    if not isinstance(value, dict):
        raise BuildError(f"Expected a JSON object: {path}")
    return value


def validate_manifest(pack_dir: Path, expected_module_type: str) -> dict:
    manifest_path = pack_dir / "manifest.json"
    manifest = read_json(manifest_path)

    if manifest.get("format_version") != 2:
        raise BuildError(f"{manifest_path}: manifest format_version must be 2")

    header = manifest.get("header")
    modules = manifest.get("modules")
    if not isinstance(header, dict) or not isinstance(modules, list) or not modules:
        raise BuildError(f"{manifest_path}: missing header or modules")

    try:
        UUID(header["uuid"])
        header_version = header["version"]
        if len(header_version) != 3 or any(not isinstance(n, int) or n < 0 for n in header_version):
            raise ValueError("version must contain three non-negative integers")
        min_engine = header["min_engine_version"]
        if len(min_engine) != 3 or any(not isinstance(n, int) or n < 0 for n in min_engine):
            raise ValueError("min_engine_version must contain three non-negative integers")
        for module in modules:
            UUID(module["uuid"])
            if module.get("type") != expected_module_type:
                raise ValueError(f"expected module type {expected_module_type!r}")
            if module.get("version") != header_version:
                raise ValueError("module version must match header version")
    except (KeyError, TypeError, ValueError) as error:
        raise BuildError(f"{manifest_path}: invalid manifest metadata: {error}") from error

    return manifest


def validate_project(root: Path = ROOT) -> None:
    behavior_dir = root / "behavior_pack"
    resource_dir = root / "resource_pack"

    for pack_dir in (behavior_dir, resource_dir):
        if not (pack_dir / "manifest.json").is_file():
            raise BuildError(f"Missing required file: {pack_dir / 'manifest.json'}")

    behavior = validate_manifest(behavior_dir, "data")
    resource = validate_manifest(resource_dir, "resources")

    behavior_uuid = behavior["header"]["uuid"]
    resource_uuid = resource["header"]["uuid"]
    behavior_dependencies = {entry.get("uuid") for entry in behavior.get("dependencies", [])}
    resource_dependencies = {entry.get("uuid") for entry in resource.get("dependencies", [])}

    if resource_uuid not in behavior_dependencies:
        raise BuildError("Behavior Pack must depend on the Resource Pack UUID.")
    if behavior_uuid not in resource_dependencies:
        raise BuildError("Resource Pack must depend on the Behavior Pack UUID.")

    item_path = behavior_dir / "items" / "zulfiqar.item.json"
    item = read_json(item_path)
    item_definition = item.get("minecraft:item", {})
    description = item_definition.get("description", {})
    components = item_definition.get("components", {})

    if description.get("identifier") != ITEM_ID:
        raise BuildError(f"{item_path}: unexpected item identifier")
    if components.get("minecraft:icon") != TEXTURE_KEY:
        raise BuildError(f"{item_path}: item icon must reference {TEXTURE_KEY!r}")
    if components.get("minecraft:max_stack_size") != 1:
        raise BuildError(f"{item_path}: expected max stack size of 1")
    if components.get("minecraft:damage") != 20:
        raise BuildError(f"{item_path}: expected declared damage value of 20")

    texture_map = read_json(resource_dir / "textures" / "item_texture.json")
    texture_entry = texture_map.get("texture_data", {}).get(TEXTURE_KEY, {})
    if texture_entry.get("textures") != TEXTURE_PATH:
        raise BuildError("Item texture mapping does not point to the expected texture path.")

    texture_file = resource_dir / TEXTURE_PATH
    if not texture_file.is_file():
        raise BuildError(f"Missing item texture: {texture_file}")
    if not texture_file.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
        raise BuildError(f"Item texture is not a valid PNG file: {texture_file}")

    language_file = resource_dir / "texts" / "en_US.lang"
    if not language_file.is_file() or LANGUAGE_KEY not in language_file.read_text(encoding="utf-8").splitlines():
        raise BuildError(f"Missing language entry: {LANGUAGE_KEY}")

    for pack_dir in (behavior_dir, resource_dir):
        json_files = sorted(pack_dir.rglob("*.json"))
        if not json_files:
            raise BuildError(f"No JSON files found in {pack_dir.name}")
        for path in json_files:
            read_json(path)
            print(f"Validated JSON: {path.relative_to(root)}")

    print("Validated pack manifests, dependency links, item definition, texture, and localization.")


def zip_info(name: str) -> ZipInfo:
    info = ZipInfo(name, date_time=FIXED_ZIP_TIME)
    info.compress_type = ZIP_DEFLATED
    info.external_attr = 0o100644 << 16
    return info


def make_mcpack(pack_dir: Path) -> bytes:
    buffer = BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(pack_dir.rglob("*")):
            if path.is_file():
                archive.writestr(zip_info(path.relative_to(pack_dir).as_posix()), path.read_bytes())
    return buffer.getvalue()


def build(root: Path = ROOT, output: Path | None = None) -> Path:
    validate_project(root)
    destination = output or (root / "dist" / OUTPUT.name)
    destination.parent.mkdir(parents=True, exist_ok=True)

    packs = {
        "The-ZULFIQAR-Behavior.mcpack": make_mcpack(root / "behavior_pack"),
        "The-ZULFIQAR-Resources.mcpack": make_mcpack(root / "resource_pack"),
    }

    with ZipFile(destination, "w", compression=ZIP_DEFLATED, compresslevel=9) as addon:
        for filename, payload in packs.items():
            addon.writestr(zip_info(filename), payload)

    with ZipFile(destination, "r") as addon:
        if addon.testzip() is not None:
            raise BuildError("The generated .mcaddon archive failed its integrity check.")
        if set(addon.namelist()) != set(packs):
            raise BuildError("The generated .mcaddon does not contain exactly two pack archives.")
        for filename in addon.namelist():
            with ZipFile(BytesIO(addon.read(filename)), "r") as pack:
                if "manifest.json" not in pack.namelist() or pack.testzip() is not None:
                    raise BuildError(f"Generated pack is invalid: {filename}")

    print(f"Built and verified: {destination}")
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="validate source files without creating an archive")
    parser.add_argument("--output", type=Path, help="optional output path for the .mcaddon file")
    args = parser.parse_args()

    try:
        if args.check_only:
            validate_project()
        else:
            build(output=args.output)
    except (BuildError, OSError, KeyError, TypeError, ValueError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
