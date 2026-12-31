# Metal lock: notes for AI agents

One adjustable lock plate with a keyhole, a swinging cover and a sliding bolt. It holds no shape code of its own apart from the two cutters: it places two `Metal sheet`, one `Metal fastener` and two `Metal bar` node groups. It's made for Blender only, with geometry nodes. `README.md` explains every setting to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Metal lock.blend` | The adjustable model. The node group is called `Metal lock` |
| `asset.json` | The version, the common sizes, and which other repositories the file links to |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Metal lock.blend", link=False) as (src, dst):
    dst.node_groups = ["Metal lock"]
group = dst.node_groups[0]
obj = bpy.data.objects.new("My piece", bpy.data.meshes.new("My piece"))
bpy.context.scene.collection.objects.link(obj)
mod = obj.modifiers.new("Metal lock", "NODES")
mod.node_group = group
ids = {s.name: s.identifier for s in group.interface.items_tree
       if s.item_type == "SOCKET" and s.in_out == "INPUT"}
settings = {"Cover swing": 1.6, "Outline": "Shield", "Height": 0.115}
for name, value in settings.items():
    getattr(mod.properties.inputs, ids[name]).value = value
```

- Set values through `modifier.properties.inputs`, as above. In Blender 5.3 the older `modifier["Socket_2"]` way fails.
- Find inputs by name, not number. The numbers can change between versions.
- Units are metres, and angles are radians.

## What to rely on

- **Origin:** the middle of the round part of the keyhole, on the back of the plate. The front faces +Z and the slot points towards -Y.
- **Materials:** one slot, `Metal`. The files hold plain placeholders on purpose. The shape never includes a finish. [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) is made to go with it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Detail levels:** Hero, Standard and Background share the same names, sizes and origins, so they can be swapped.
- **Attributes:** `wear` for rubbed edges and `cavity` for rust pits, both on points.
- **The keyhole is cut by [metal-sheet](https://github.com/StoryUniverseStudio/metal-sheet),** so change its shape there. `build_cutter` repeats the same shape for cutting wood, so change both together.
- **To cut wood,** use the `Keyhole cutter` object in `Metal lock.blend` as the object of an Exact Boolean, with Materials set to Transfer. Without a Material of its own, the inside of the cut renders white.
- **Keys:** [metal-key](https://github.com/StoryUniverseStudio/metal-key) fits when Keyhole width, Keyhole height and Slot width match.
- **Cover swing** is in radians, and turns around the rivet above the keyhole.
- **The bolt** runs behind the plate, inside the wood, and starts just above the keyhole. It is off by default.
- **The hasp slot and bolt** are off by default. Slot position is from the middle of the plate, not from the keyhole. Locked goes from 0 to 1.
- **`Pocket cutter`** clears the wood for the loop and bolt. Put it at the middle of the slot, with the lock's rotation, and use it like the keyhole cutter.
- **Holes** go down both sides of a square plate and down the middle of the others, so they never land outside the outline.
- **Background has no keyhole or holes.**
- **The parts inside are linked, not copied.** `Metal lock.blend` links to [Metal sheet](https://github.com/StoryUniverseStudio/metal-sheet), [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) and [Metal bar](https://github.com/StoryUniverseStudio/metal-bar), so keep their folders beside this one. A file that appends it gets the same links.

## Change it

The script is `metal-lock/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Common sizes are `presets` in `asset.json`. Look at it close up and from a few metres away, at all three detail levels.
