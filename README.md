# Metal lock

One adjustable lock plate for Blender, for chests, doors, cupboards and drawers. It has a real keyhole, a cover that swings aside and a bolt that slides.

![A chest lock with its cover swung aside, nailed to an oak board, beside its key](images/preview.jpg)

- **It works:** swing the cover and slide the bolt with one setting each, or animate them
- **Keys that fit:** give [Metal key](https://github.com/StoryUniverseStudio/metal-key) the same three keyhole sizes
- **Built from other parts:** a [Metal sheet](https://github.com/StoryUniverseStudio/metal-sheet), a [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) and a [Metal bar](https://github.com/StoryUniverseStudio/metal-bar). The adjustable file links to them, so it needs their folders beside this one. The finished shapes work on their own
- **Real geometry:** hammer marks, worn edges and rust pits are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The adjustable file links to [Metal sheet](https://github.com/StoryUniverseStudio/metal-sheet), [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) and [Metal bar](https://github.com/StoryUniverseStudio/metal-bar). This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/metal-lock
python3 asset-format/asset_tool.py fetch metal-lock
```

1. **For an adjustable one,** open `Metal lock.blend`, or append the **Metal lock** object to your scene. Select it and change the settings in its Geometry Nodes modifier.
2. **For a common size,** use the settings under [Common sizes](#common-sizes).
3. Replace the placeholder **Metal** material with [Forged iron](https://github.com/StoryUniverseStudio/forged-iron), which is what the pictures here show, or with your own.

The back of the plate is at Z = 0, the front faces +Z, and the slot points down, towards -Y. The origin is the middle of the round part of the keyhole. Made and tested in Blender 5.3. Older versions haven't been tested.

![Rounded, square, shield and oval locks. The square one has its bolt out](images/kinds.jpg)

## Cutting the keyhole through wood

`Metal lock.blend` also has a **Keyhole cutter**, which makes the hole in whatever is behind the plate:

1. Append it, and put it at the same place and rotation as the lock.
2. Give it the lock's three keyhole sizes, and set its Material to the wood.
3. Add a Boolean modifier to the wood, set to Difference, with the cutter as its object. Set the solver to Exact and Materials to Transfer.

It doesn't render. Depth sets how far it goes in, so keep it less than the thickness of the wood to stop light showing through.

## Using it with a hasp

![A hasp lifted off the lock, with the slot showing](images/hasp.jpg)

Turn on **Hasp slot** and **Hasp bolt**, and add a [Metal hasp](https://github.com/StoryUniverseStudio/metal-hasp). Its loop drops into the slot, and **Locked** slides the bolt through it.

The loop and bolt need space in the wood. `Metal lock.blend` has a **Pocket cutter** for that. Use it like the keyhole cutter, but put it at the middle of the slot.

## Settings

| Setting | What it does |
|---|---|
| Cover swing | 0 hangs over the keyhole. 90 degrees either way clears it |
| Bolt out | How far the bolt sticks out past the plate |
| Outline | Square, Rounded, Oval or Shield |
| Height, Width, Thickness | The plate |
| Point length | For a shield, where the sides start to curve in |
| Holes, Hole size, Hole margin | Nail holes. A square plate has them down both sides, and others down the middle |
| Keyhole position | Up or down from the middle |
| Keyhole width, Keyhole height, Slot width | The keyhole |
| Cover | Turns the cover on or off |
| Bolt, Bolt direction | Turns the bolt on, going sideways or up |
| Hasp slot, position, length and width | A slot for the loop on a [Metal hasp](https://github.com/StoryUniverseStudio/metal-hasp) |
| Hasp bolt, Locked | A bolt behind the slot. 1 goes through the loop, and 0 is clear of it |
| Hasp bolt depth | How far behind the surface it runs |
| Bolt width, Bolt depth | Its size, and how far behind the surface it runs |
| Seed | A different one for each number |
| Unevenness, Hammer marks, Edge wear | From machine-made to hand-forged |
| Pitting | Small rust pits. Hero only |
| Metal | The material |
| Detail | Hero, Standard or Background |

There's no mechanism inside. The keyhole and nail holes don't show at Background.

## Common sizes

These are settings, not finished files. Each one is under `presets` in [asset.json](asset.json), so you can set the same numbers yourself, or have a finished shape made. For that you need [Asset format](https://github.com/StoryUniverseStudio/asset-format) in a folder beside this one:

```
blender -b --factory-startup --python-exit-code 1 -P ../asset-format/compile.py -- asset.json --library .. --make "chest-lock-100:Hero"
```

| Lock | Outline | Extras |
|---|---|---|
| Chest lock 100 | Square | Cover |
| Shield lock 115 | Shield | Cover |
| Door lock 120 | Rounded | Cover |
| Bolt lock 100 | Square | Cover swung aside, bolt out |
| Hasp lock 100 | Square | Cover, slot and bolt for a hasp |
| Drawer lock 60 | Oval | None |

Covers and bolts are fixed in finished shapes made from these, so use the adjustable lock for anything that moves. Nails aren't included, but [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) has some that fit.

Names, sizes and origins match at every level, so you can swap one level for another.

## Detail levels

![Hero on the left, Standard in the middle, Background on the right, with no keyhole](images/detail-levels.jpg)

| Level | Faces on Chest lock 100 |
||---|---|
| Hero | About 33,100 |
| Standard | About 6,600 |
| Background | 102 |

![Close-up at Hero detail](images/close-up.jpg)

## Using your own metal

- The UV map is called `UVMap`. One UV unit is 1 metre.
- Two point attributes, from 0 to 1, are there for your material to use: `wear` for rubbed edges and `cavity` for rust pits.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The pictures use [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) and [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), made from the textures below with their colours adjusted. The board is a [Wooden board](https://github.com/StoryUniverseStudio/wooden-board), the nails are [Metal fasteners](https://github.com/StoryUniverseStudio/metal-fastener) and the key is a [Metal key](https://github.com/StoryUniverseStudio/metal-key).

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Iron, in the pictures | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Oak, in the first picture | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Oak ends, in the first picture | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.3.0:** finished files are no longer stored here. Their settings are under `presets` in `asset.json`, and [Asset format](https://github.com/StoryUniverseStudio/asset-format) makes them. The script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The adjustable file is the same
- **1.2.0:** the adjustable file links to its parts instead of holding copies, so it needs their folders beside it. The shapes and settings are the same
- **1.1.2:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.1.1:** adds asset.json, which lists the version and what this needs
- **1.1.0:** adds a slot and bolt for a hasp, and a cutter to make room for them. Existing locks look the same
- **1.0.0:** first version
