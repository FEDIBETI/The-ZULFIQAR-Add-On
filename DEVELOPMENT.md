# Development Guide

This document describes the editable source project and its local validation workflow. It is separate from the public release notes.

## Project layout

- `behavior_pack/` contains the item definition and Behavior Pack manifest.
- `resource_pack/` contains localization, item texture mapping, artwork, and Resource Pack manifest.
- `scripts/build_mcaddon.py` validates the project and creates the installable archive.
- `tests/` contains automated checks for validation and archive structure.
- `.github/workflows/validate.yml` runs tests and creates a CI artifact.
- `.github/workflows/release.yml` is the separate tag-triggered release workflow.

## Local setup

Python 3.10 or newer is recommended. No third-party Python packages are required.

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

Validate source files without creating an archive:

```bash
python scripts/build_mcaddon.py --check-only
```

Build the add-on:

```bash
python scripts/build_mcaddon.py
```

The generated file is written to `dist/The-ZULFIQAR-Add-On.mcaddon`. You can choose another output path with `--output`.

## Archive structure

The builder creates two standalone pack archives, each with its own `manifest.json` at its root:

- `The-ZULFIQAR-Behavior.mcpack`
- `The-ZULFIQAR-Resources.mcpack`

Those two files are placed inside the outer `.mcaddon` archive. The builder then reopens the generated archive and verifies that both nested packs are readable and contain their manifests.

## Compatibility and identity

The item identifier is `fedibeti:zulfiqar`. The Behavior Pack and Resource Pack are linked by UUID dependencies in their manifests.

When changing a pack UUID, update the matching dependency in the other pack's manifest. Do not change the item identifier unless intentionally making a breaking change for worlds that already use the item.

Keep the item icon key in `behavior_pack/items/zulfiqar.item.json`, the key in `resource_pack/textures/item_texture.json`, and the PNG path in sync.

## CI and releases

The validation workflow runs unit tests, validates the project, builds the archive, and uploads a temporary Actions artifact. This does not publish a GitHub Release.

The release workflow is separate and is triggered only by a pushed version tag matching `v*`. Do not create or push a version tag during ordinary source development.
