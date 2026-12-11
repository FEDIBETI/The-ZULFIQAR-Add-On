# ⚔️ The ZULFIQAR Add-On

A Minecraft Bedrock Edition add-on that adds **ZULFIQAR**, a custom sword item, to the game.

Created by **FEDIBETI**.

## Features

- Custom item identifier: `fedibeti:zulfiqar`
- In-game display name: `ZULFIQAR`
- Attack damage: **20**
- Maximum stack size: **1**
- Enchantability value: **50** (sword enchantment slot)
- Uses a custom item texture.
- Includes a Behavior Pack and a Resource Pack.

## Compatibility

The Behavior Pack manifest declares a minimum engine version of **1.20.0**. The item definition uses format version **1.20.50**. The Resource Pack manifest declares a minimum engine version of **1.16.0**.

For best compatibility, use a Bedrock version that supports the item definition format used by this add-on. Compatibility may vary across game versions.

## Installation

1. Download the `.mcaddon` release/package.
2. Open the file with Minecraft Bedrock Edition.
3. Wait for Minecraft to import both packs.
4. In your world settings, enable **The ZULFIQAR Add-On Behavior Pack** and **The ZULFIQAR Add-On Resource Pack**.
5. Enter the world and obtain the item using the item identifier `fedibeti:zulfiqar` (for example, with the appropriate Bedrock give command).

## Source structure

```
behavior_pack/
├── manifest.json
└── items/
    └── zulfiqar.item.json

resource_pack/
├── manifest.json
├── texts/
│   └── en_US.lang
└── textures/
    ├── item_texture.json
    └── items/
        └── zulfiqar.png
```

## Building the .mcaddon

The two pack folders are the editable source. To package them manually:

1. Zip the `behavior_pack` and `resource_pack` folders together.
2. Rename the resulting archive from `.zip` to `.mcaddon`.
3. Open the `.mcaddon` file with Minecraft to import it.

Keep each pack's `manifest.json` at the root of its respective pack folder.

## Credits

- **Creator:** FEDIBETI
- **Item authoring tool recorded in pack metadata:** Blockbench Item Wizard 1.2.4

## Copyright

Copyright © 2026 FEDIBETI. All rights reserved for the original add-on files and original artwork created for this project, subject to any third-party rights that may apply.

See [COPYRIGHT.md](COPYRIGHT.md) for the project's copyright notice.

The historical and cultural concept of Zulfiqar is not claimed as the creator's property. Minecraft is a trademark of Microsoft. This is an independent community add-on and is not affiliated with or endorsed by Mojang or Microsoft.

## Reporting issues

If you encounter an issue, please open a GitHub Issue and include:
- Your Minecraft Bedrock version.
- Whether both packs are enabled.
- The steps needed to reproduce the issue.
- Any relevant error message.

---

Made by **FEDIBETI**. ⚔️
