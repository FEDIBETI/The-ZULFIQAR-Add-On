# ⚔️ The ZULFIQAR Add-On

A custom-item add-on for **Minecraft Bedrock Edition**, created by **FEDIBETI**.

The add-on introduces **ZULFIQAR**, a custom sword item, through a linked Behavior Pack and Resource Pack.

[![Validate and build add-on](https://github.com/FEDIBETI/The-ZULFIQAR-Add-On/actions/workflows/validate.yml/badge.svg)](https://github.com/FEDIBETI/The-ZULFIQAR-Add-On/actions/workflows/validate.yml)

## Features

| Property | Value |
| --- | --- |
| Item name | ZULFIQAR |
| Identifier | `fedibeti:zulfiqar` |
| Attack damage | 20 |
| Maximum stack size | 1 |
| Enchantability | 50 (sword slot) |
| Custom texture | Included |

## Download and install

1. Open the repository's [Releases page](https://github.com/FEDIBETI/The-ZULFIQAR-Add-On/releases/latest) and download the add-on from the latest release.
2. If the downloaded filename ends in `.zip` (for example, `The.ZULFIQAR.Add-On.mcaddon.zip`), extract the ZIP archive first.
3. Find the `.mcaddon` file inside the extracted folder.
4. Open that `.mcaddon` file with Minecraft Bedrock Edition and allow Minecraft to import it.
5. Open your world settings and enable both **The ZULFIQAR Add-On Behavior Pack** and **The ZULFIQAR Add-On Resource Pack**.
6. Enter the world. The item identifier is `fedibeti:zulfiqar`; use the appropriate Bedrock command or item-access method for your version.

**Important:** Do not just rename the outer ZIP file to `.mcaddon`. Extract it and open the actual `.mcaddon` file inside.

## Compatibility

- The Behavior Pack manifest declares a minimum engine version of **1.20.0**.
- The item definition uses format version **1.20.50**.
- The Resource Pack manifest declares a minimum engine version of **1.16.0**.

For the most reliable experience, use a Minecraft Bedrock version that supports the item definition format. Actual compatibility can vary by game version.

## Source code

The editable source is included in this repository:

```text
.
├── behavior_pack/
│   ├── manifest.json
│   └── items/
│       └── zulfiqar.item.json
├── resource_pack/
│   ├── manifest.json
│   ├── texts/
│   │   └── en_US.lang
│   └── textures/
│       ├── item_texture.json
│       └── items/
│           └── zulfiqar.png
├── scripts/
│   └── build_mcaddon.py
├── .github/
│   └── workflows/
│       ├── release.yml
│       └── validate.yml
├── CHANGELOG.md
└── COPYRIGHT.md
```

## Build it yourself

You need Python 3. Run this command from the repository root:

```bash
python scripts/build_mcaddon.py
```

The script validates the pack JSON files and checks that the Behavior Pack and Resource Pack dependencies point to each other's manifest UUIDs. It then creates:

```text
dist/The-ZULFIQAR-Add-On.mcaddon
```

The `dist/` folder is generated automatically and is not committed to the repository.

## Automated builds and releases

- Every push to `main`, pull request, or manual workflow run validates the source and builds an installable `.mcaddon` artifact.
- Pushing a version tag such as `v1.0.0` triggers the release workflow, which builds the add-on and attaches the package to a GitHub Release.
- The release workflow generates release notes automatically.

## Project history

See [CHANGELOG.md](CHANGELOG.md) for version history.

## Credits

- **Creator:** FEDIBETI
- **Item authoring tool recorded in the original pack metadata:** Blockbench Item Wizard 1.2.4

## Copyright and disclaimer

Copyright © 2026 FEDIBETI. All rights reserved for the original project files and artwork, subject to applicable third-party rights. See [COPYRIGHT.md](COPYRIGHT.md).

The project does not claim ownership of the historical or cultural concept of Zulfiqar. Minecraft is a trademark of Microsoft. This is an independent community project and is not affiliated with, sponsored by, or endorsed by Mojang or Microsoft.

## Bug reports

If you find a problem, [open an issue](https://github.com/FEDIBETI/The-ZULFIQAR-Add-On/issues) and include:
- Your Minecraft Bedrock version.
- Whether both packs are enabled.
- Steps to reproduce the issue.
- Any relevant error message.

---

**Made by FEDIBETI.** ⚔️
