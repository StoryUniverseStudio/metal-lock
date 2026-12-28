"""Builds the Metal lock node group: a Metal sheet with a keyhole, a riveted cover and a sliding bolt. Also builds the Keyhole cutter. Imported by the other scripts."""
import bpy, math
OUTLINES = 'Square', 'Rounded', 'Oval', 'Shield'


def build(sheet, fastener, bar):
    g = bpy.data.node_groups.new('Metal lock', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N = g.nodes.new; L = g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    def S(p, n, t, d=None, lo=None, hi=None, sub=None, tip=''):
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t, parent=p); s.description = tip
        if sub: s.subtype = sub
        if d is not None: s.default_value = d
        if lo is not None: s.min_value = lo
        if hi is not None: s.max_value = hi
        return s
    S(None, 'Cover swing', 'Float', 0., -math.pi, math.pi, 'ANGLE', '0 hangs over the keyhole')
    S(None, 'Bolt out', 'Float', .012, 0, 1, 'DISTANCE', 'How far the bolt sticks out past the plate')
    p = I.new_panel('Plate'); outline = S(p, 'Outline', 'Menu'); S(p, 'Height', 'Float', .1, .01, 2, 'DISTANCE'); S(p, 'Width', 'Float', .09, .01, 2, 'DISTANCE'); S(p, 'Thickness', 'Float', .002, .0005, .03, 'DISTANCE'); S(p, 'Point length', 'Float', .07, .005, 2, 'DISTANCE', 'For a shield, where the sides start to curve in')
    S(p, 'Holes', 'Int', 2, 0, 50, tip='From top to bottom. A square plate has them down both sides, others down the middle'); S(p, 'Hole size', 'Float', .005, .001, .05, 'DISTANCE', 'Diameter'); S(p, 'Hole margin', 'Float', .011, .002, .5, 'DISTANCE', 'From the top and bottom')
    p = I.new_panel('Keyhole'); S(p, 'Keyhole position', 'Float', 0., -1, 1, 'DISTANCE', 'Up or down from the middle of the plate'); S(p, 'Keyhole width', 'Float', .011, .002, .2, 'DISTANCE', 'Of the round part. Use the same three sizes in Metal key'); S(p, 'Keyhole height', 'Float', .026, .003, .5, 'DISTANCE', 'Top to bottom'); S(p, 'Slot width', 'Float', .005, .001, .1, 'DISTANCE')
    p = I.new_panel('Cover'); S(p, 'Cover', 'Bool', True, tip='A small plate on a rivet, to keep dust out')
    p = I.new_panel('Bolt'); S(p, 'Bolt', 'Bool', False); way = S(p, 'Bolt direction', 'Menu'); S(p, 'Bolt width', 'Float', .016, .002, .2, 'DISTANCE'); S(p, 'Bolt depth', 'Float', .012, 0, .5, 'DISTANCE', 'How far behind the surface it runs')
    p = I.new_panel('Condition'); S(p, 'Seed', 'Int', 1, 0, 100000, tip='A different handle for each number')
    cond = ('Unevenness', .5, 'Slightly wavy, from being forged by hand'), ('Hammer marks', .5, 'Shallow, overlapping dents'), ('Edge wear', .4, 'Rubbed, softened edges'), ('Pitting', .3, 'Small rust pits. Hero only')
    for n, d, tip in cond: S(p, n, 'Float', d, 0, 1, 'FACTOR', tip)
    p = I.new_panel('Materials'); S(p, 'Metal', 'Material')
    detail = S(None, 'Detail', 'Menu', tip='Hero for close-ups, Standard for a few metres away, Background for filling a scene')
    p = I.new_panel('Hasp'); S(p, 'Hasp slot', 'Bool', False, tip='A slot for the loop on a Metal hasp'); S(p, 'Hasp slot position', 'Float', .03, -1, 1, 'DISTANCE', 'Up or down from the middle of the plate'); S(p, 'Hasp slot length', 'Float', .0245, .003, .5, 'DISTANCE'); S(p, 'Hasp slot width', 'Float', .0065, .002, .1, 'DISTANCE')
    S(p, 'Hasp bolt', 'Bool', False, tip='A bolt behind the slot, which holds the loop'); S(p, 'Locked', 'Float', 1., 0, 1, 'FACTOR', '1 is through the loop, and 0 is clear of it'); S(p, 'Hasp bolt depth', 'Float', .0055, 0, .2, 'DISTANCE', 'How far behind the surface it runs')
    gi = N('NodeGroupInput').outputs
    def put(v, s):
        if isinstance(v, bpy.types.NodeSocket): L(v, s)
        else: s.default_value = v
    def m(op, *a):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate(a): put(v, n.inputs[i])
        return n.outputs[0]
    add, sub, mul = (lambda a, b, op=op: m(op, a, b) for op in ('ADD', 'SUBTRACT', 'MULTIPLY'))
    def xyz(*v):
        n = N('ShaderNodeCombineXYZ'); [put(q, n.inputs[i]) for i, q in enumerate(v)]; return n.outputs[0]
    def number(socket, names):   # reads a menu as a number, so several parts can share it
        n = N('GeometryNodeMenuSwitch'); n.data_type = 'INT'; n.enum_items.clear(); L(gi[socket], n.inputs[0])
        for i, q in enumerate(names): n.enum_items.new(q); n.inputs[q].default_value = i
        return n.outputs[0]
    def name(number_, target, names):   # and passes the choice on by name
        n = N('GeometryNodeIndexSwitch'); n.data_type = 'MENU'; [n.index_switch_items.new() for _ in names[2:]]; L(number_, n.inputs[0]); L(n.outputs[0], target)
        for i, q in enumerate(names): n.inputs[i + 1].default_value = q
    LEVELS = 'Hero', 'Standard', 'Background'; which = number('Detail', LEVELS); shape = number('Outline', OUTLINES); up = number('Bolt direction', ('Sideways', 'Up'))
    def part(group, **k):
        n = N('GeometryNodeGroup'); n.node_tree = group
        for q in [c[0] for c in cond] + ['Metal']: L(gi[q], n.inputs[q])
        for q, v in k.items(): put(v, n.inputs[q.replace('_', ' ')])
        name(which, n.inputs['Detail'], LEVELS); return n
    def place(geo, move, turn):
        n = N('GeometryNodeTransform'); L(geo, n.inputs['Geometry']); put(move, n.inputs['Translation']); put(turn, n.inputs['Rotation']); return n.outputs[0]
    def wanted(socket, geo):
        n = N('GeometryNodeSwitch'); n.input_type = 'GEOMETRY'; L(gi[socket], n.inputs[0]); L(geo, n.inputs[2]); return n.outputs[0]
    T = gi['Thickness']; rad = mul(gi['Keyhole width'], .5); drop = sub(gi['Keyhole height'], rad); seed = mul(gi['Seed'], 4); up_ = lambda a, b: add(mul(sub(1, up), a), mul(up, b)); out = N('GeometryNodeJoinGeometry'); quarter = (0, 0, math.pi / 2)
    # the plate. Its End 1 points down
    n = part(sheet, Length=gi['Height'], Width=gi['Width'], Thickness=T, Tip_length=gi['Point length'], Holes=gi['Holes'], Hole_rows=add(1, m('LESS_THAN', shape, .5)), Hole_size=gi['Hole size'], Hole_margin=gi['Hole margin'], Keyhole=True, Keyhole_position=gi['Keyhole position'], Keyhole_width=gi['Keyhole width'], Keyhole_height=gi['Keyhole height'], Slot_width=gi['Slot width'], Opening=gi['Hasp slot'], Opening_position=gi['Hasp slot position'], Opening_length=gi['Hasp slot length'], Opening_width=gi['Hasp slot width'], Seed=seed)
    name(shape, n.inputs['End 1'], OUTLINES); name(shape, n.inputs['End 2'], ('Square', 'Rounded', 'Oval', 'Square')); L(place(n.outputs[0], xyz(0, mul(gi['Keyhole position'], -1), 0), quarter), out.inputs[0])
    # the cover hangs from a rivet just above the keyhole
    wide = add(gi['Keyhole width'], .007); above = add(rad, mul(wide, .45)); top = mul(wide, .36); long = add(add(above, add(drop, .004)), top); thick = .0016
    n = part(sheet, Length=long, Width=wide, Thickness=thick, End_1='Rounded', End_2='Rounded', Taper=.3, Seed=add(seed, 1)); L(mul(gi['Hammer marks'], .3), n.inputs['Hammer marks'])
    hang = place(n.outputs[0], xyz(0, sub(top, mul(long, .5)), 0), quarter); n = part(fastener, Length=thick, Shaft_width=.003, Shaft_shape='Round', End_1='Domed', End_2='None', Size_1=mul(wide, .42), Height_1=mul(wide, .15), Seed=add(seed, 2)); rivet = place(n.outputs[0], (0, 0, thick), (0, 0, 0))
    both = N('GeometryNodeJoinGeometry'); [L(place(q, xyz(0, above, add(T, .0004)), xyz(0, 0, gi['Cover swing'])), both.inputs[0]) for q in (hang, rivet)]; L(wanted('Cover', both.outputs[0]), out.inputs[0])
    # the bolt runs behind the plate, above the keyhole, to its side or top edge and beyond
    bw = gi['Bolt width']; start = add(rad, .004); edge = sub(mul(gi['Height'], .5), gi['Keyhole position']); reach = add(up_(mul(gi['Width'], .5), sub(edge, start)), gi['Bolt out'])
    n = part(bar, Shape='Straight', Length=reach, Section='Square', Bar_width=bw, Flatness=.4, Edge_radius=.001, End_1='Cut', End_2='Cut', Seed=add(seed, 3)); mid = mul(reach, .5)
    L(wanted('Bolt', place(n.outputs[0], xyz(up_(mid, 0), add(start, up_(mul(bw, .5), mid)), mul(gi['Bolt depth'], -1)), xyz(0, 0, mul(up, math.pi / 2)))), out.inputs[0])
    # the hasp's own bolt slides sideways behind the slot
    long = mul(gi['Hasp slot width'], 4); clear = add(add(mul(long, .5), mul(gi['Hasp slot width'], .5)), .0015)
    n = part(bar, Shape='Straight', Length=long, Section='Square', Bar_width=mul(gi['Hasp slot length'], .285), Flatness=.4, Edge_radius=.0006, End_1='Cut', End_2='Cut', Seed=add(seed, 3))
    L(wanted('Hasp bolt', place(n.outputs[0], xyz(mul(clear, sub(gi['Locked'], 1)), sub(gi['Hasp slot position'], gi['Keyhole position']), mul(gi['Hasp bolt depth'], -1)), (0, 0, 0))), out.inputs[0])
    L(out.outputs[0], N('NodeGroupOutput').inputs[0]); outline.default_value = 'Square'; way.default_value = 'Sideways'; detail.default_value = 'Hero'; return g


def build_cutter():   # a closed keyhole shape for cutting through whatever is behind the plate
    g = bpy.data.node_groups.new('Keyhole cutter', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N = g.nodes.new; L = g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    def S(p, n, t, d=None, lo=None, hi=None, sub=None, tip=''):
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t, parent=p); s.description = tip
        if sub: s.subtype = sub
        if d is not None: s.default_value = d
        if lo is not None: s.min_value = lo
        if hi is not None: s.max_value = hi
        return s
    S(None, 'Keyhole width', 'Float', .011, .002, .2, 'DISTANCE', 'Use the same three sizes as the lock'); S(None, 'Keyhole height', 'Float', .026, .003, .5, 'DISTANCE'); S(None, 'Slot width', 'Float', .005, .001, .1, 'DISTANCE'); S(None, 'Room', 'Float', .0005, 0, .05, 'DISTANCE', 'Extra on every side'); S(None, 'Depth', 'Float', .04, .001, 5, 'DISTANCE', 'How far it goes in'); S(None, 'Material', 'Material', tip='For the inside of the cut')
    gi = N('NodeGroupInput').outputs
    def put(v, s):
        if isinstance(v, bpy.types.NodeSocket): L(v, s)
        else: s.default_value = v
    def m(op, *a):
        n = N('ShaderNodeMath'); n.operation = op
        for i, v in enumerate(a): put(v, n.inputs[i])
        return n.outputs[0]
    add, sub, mul = (lambda a, b, op=op: m(op, a, b) for op in ('ADD', 'SUBTRACT', 'MULTIPLY'))
    def xyz(*v):
        n = N('ShaderNodeCombineXYZ'); [put(q, n.inputs[i]) for i, q in enumerate(v)]; return n.outputs[0]
    ARC = 61; COUNT = ARC + 2; n = N('GeometryNodeMeshCylinder'); n.inputs['Vertices'].default_value = COUNT; n.inputs['Depth'].default_value = 2; cyl = n.outputs[0]
    i = m('MODULO', N('GeometryNodeInputIndex').outputs[0], COUNT); s = N('ShaderNodeSeparateXYZ'); L(N('GeometryNodeInputPosition').outputs[0], s.inputs[0]); front = m('GREATER_THAN', s.outputs[2], 0)
    R = add(mul(gi['Keyhole width'], .5), gi['Room']); w = m('MINIMUM', add(mul(gi['Slot width'], .5), gi['Room']), mul(R, .95)); down = mul(sub(add(gi['Keyhole height'], mul(gi['Room'], 1)), mul(gi['Keyhole width'], .5)), -1); a = m('ARCSINE', m('DIVIDE', w, R))
    t = add(add(a, -math.pi / 2), mul(m('DIVIDE', i, ARC - 1), sub(math.tau, mul(a, 2)))); slot = m('GREATER_THAN', i, ARC - .5); side = sub(mul(m('GREATER_THAN', i, ARC + .5), 2), 1); pick = lambda f, p, q: add(mul(sub(1, f), p), mul(f, q))
    p = N('GeometryNodeSetPosition'); L(cyl, p.inputs['Geometry']); L(xyz(pick(slot, mul(R, m('COSINE', t)), mul(side, w)), pick(slot, mul(R, m('SINE', t)), down), pick(front, mul(gi['Depth'], -1), .02)), p.inputs['Position']); q = N('GeometryNodeSetMaterial'); L(p.outputs[0], q.inputs['Geometry']); L(gi['Material'], q.inputs['Material']); L(q.outputs[0], N('NodeGroupOutput').inputs[0]); return g


def new(name, g, col, **k):
    o = bpy.data.objects.new(name, bpy.data.meshes.new(name)); col.objects.link(o); md = o.modifiers.new('Metal lock', 'NODES'); md.node_group = g; setin(md, **k); return o


def setin(md, **k):
    ids = {s.name: s.identifier for s in md.node_group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v


def new_cutter(name, g, col, **k):
    o = new(name, g, col, **k); o.modifiers[0].name = 'Keyhole cutter'; o.display_type = 'WIRE'; o.hide_render = True; return o


def build_pocket():   # a plain block for cutting the space behind the plate, where a hasp's loop and bolt go
    g = bpy.data.node_groups.new('Pocket cutter', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N = g.nodes.new; L = g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    for n, d, tip in (('Width', .066, 'Side to side'), ('Height', .025, 'Up and down'), ('Depth', .015, 'How far it goes in. Keep it less than the thickness of the wood')):
        q = I.new_socket(n, in_out='INPUT', socket_type='NodeSocketFloat'); q.default_value = d; q.min_value = .001; q.subtype = 'DISTANCE'; q.description = tip
    I.new_socket('Material', in_out='INPUT', socket_type='NodeSocketMaterial').description = 'Of the wood it cuts'
    gi = N('NodeGroupInput').outputs; size = N('ShaderNodeCombineXYZ'); cube = N('GeometryNodeMeshCube'); half = N('ShaderNodeMath'); half.operation = 'MULTIPLY_ADD'; half.inputs[1].default_value = -.5; half.inputs[2].default_value = .0005; at = N('ShaderNodeCombineXYZ'); move = N('GeometryNodeTransform'); paint = N('GeometryNodeSetMaterial')
    for i, n in enumerate(('Width', 'Height', 'Depth')): L(gi[n], size.inputs[i])
    L(size.outputs[0], cube.inputs['Size']); L(gi['Depth'], half.inputs[0]); L(half.outputs[0], at.inputs[2]); L(cube.outputs[0], move.inputs['Geometry']); L(at.outputs[0], move.inputs['Translation']); L(move.outputs[0], paint.inputs['Geometry']); L(gi['Material'], paint.inputs['Material'])
    uv = N('GeometryNodeStoreNamedAttribute'); uv.data_type = 'FLOAT2'; uv.domain = 'CORNER'; uv.inputs['Name'].default_value = 'UVMap'; L(paint.outputs[0], uv.inputs['Geometry']); L(N('GeometryNodeInputPosition').outputs[0], uv.inputs['Value']); L(uv.outputs[0], N('NodeGroupOutput').inputs[0]); return g


def new_pocket(name, g, col, **k):
    o = new(name, g, col, **k); o.modifiers[0].name = 'Pocket cutter'; o.display_type = 'WIRE'; o.hide_render = True; return o
