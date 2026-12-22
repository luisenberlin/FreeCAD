# Uso: freecad -c modifica.py  (con F=ruta de la copia .FCStd)
import FreeCAD, Part, MeshPart, Sketcher, os, sys
from FreeCAD import Vector as V

F = os.environ['F']
D = os.path.dirname(F)
doc = FreeCAD.openDocument(F)
obj = lambda label: doc.getObjectsByLabel(label)[0]

# los croquis dejan de depender de numeros de cara (se renumeran al editar)
for s in doc.Objects:
    if s.TypeId == 'Sketcher::SketchObject' and s.MapMode != 'Deactivated':
        pl = s.Placement.copy()
        s.MapMode = 'Deactivated'
        s.Placement = pl

# sin referencias a aristas ni restricciones redundantes (dejaban piezas sin recalcular)
sketches = [s for s in doc.Objects if s.TypeId == 'Sketcher::SketchObject']
for s in sketches:
    while s.ExternalGeometry:
        s.delExternal(0)
    s.solve()
    for i in sorted(s.RedundantConstraints, reverse=True):
        s.delConstraint(i - 1)

def redraw(label, loops, circles=()):
    s = obj(label)
    s.deleteAllGeometry()
    for pts in loops:
        first = s.GeometryCount
        for a, b in zip(pts, pts[1:] + pts[:1]):
            s.addGeometry(Part.LineSegment(V(*a, 0), V(*b, 0)), False)
        n = len(pts)
        for i in range(n):
            s.addConstraint(Sketcher.Constraint('Coincident', first + i, 2, first + (i + 1) % n, 1))

rect = lambda x0, x1, y0, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

# --- Arduino: suelo abierto, 4 apoyos en los taladros ---
X, Y = 34.59, 26.97
# contorno sacado de la foto de la placa real (soldaduras de una Elegoo UNO R3)
redraw('Bottom-cutout', [[
    (31.15, -26.97),
    (31.15, -21.93),
    (26.23, -21.93),
    (24.59, -20.61),
    (24.59, -17.5),
    (26.23, -16.35),
    (30.9, -16.35),
    (30.9, -4.06),
    (33.44, -4.06),
    (33.44, 5.37),
    (26.23, 5.37),
    (26.23, 22.01),
    (34.59, 22.01),
    (34.59, 26.97),
    (-17.79, 26.97),
    (-17.79, 21.68),
    (-33.28, 21.68),
    (-33.28, 1.11),
    (-30.66, -0.12),
    (-30.66, -13.65),
    (-32.95, -14.47),
    (-32.95, -22.42),
    (-30.98, -23.4),
    (-30.98, -26.97),
    (-22.3, -26.97),
    (-22.3, -22.25),
    (-21.15, -21.02),
    (-11.72, -21.02),
    (-11.72, -26.97)]])
# --- huecos de USB-B y alimentacion ---
redraw('Sketch003', [rect(-37.7, -34.59, 4.5, 19.0), rect(-37.7, -34.59, -25.0, -13.5)])
pk = obj('Support-base-5'); pk.Type = 'Length'; pk.Length = 3      # de z=1 a z=-2: solo pared
redraw('Sketch006', [rect(-36.59, -34.59, -24.0, -17.0)])   # queda dentro del hueco de corriente

# --- placa de texto: se recorta por arriba (sin texto superior) ---
s = obj('Base-text-base-sketch')
s.deleteAllGeometry()
outer = [(-37.6, 29.0), (-37.6, -37.0), (-33.6, -41.0), (33.6, -41.0), (37.6, -37.0), (37.6, 29.0)]
for loop in (outer, rect(-34.4, 34.4, -26.5, 26.5)):
    for a, b in zip(loop, loop[1:] + loop[:1]):
        s.addGeometry(Part.LineSegment(V(*a, 0), V(*b, 0)), False)
obj('Base-with-text').Shapes = [obj('Texto_inferior'), obj('Base-text')]
doc.recompute()

# --- protoboard 164 x 55 x 9,5 ---
W, H, G = 164.6, 55.6, 0.3
x0, x1, y0, y1 = -W/2, W/2, 29.97, 29.97 + H
T, L, R = 3.0, 8.0, 5.5      # grosor de pared, largo de esquina, radio exterior
ym = (y0 + y1) / 2

def box(name, ax, bx, ay, by, az, bz):
    b = doc.addObject('Part::Box', name)
    b.Label = name
    b.Length, b.Width, b.Height = bx - ax, by - ay, bz - az
    b.Placement.Base = V(ax, ay, az)
    return b

pb = [box('PB_suelo_abajo', x0-T, x1+T, y0-T, y0+6, -5, -3),
      box('PB_suelo_arriba', x0-T, x1+T, y1-6, y1+T, -5, -3),
      box('PB_suelo_izq', x0-T, x0+6, y0, y1, -5, -3),
      box('PB_suelo_dcha', x1-6, x1+T, y0, y1, -5, -3),
      box('PB_travesano_izq', -40, -34, y0, y1, -5, -3),
      box('PB_travesano_dcha', 34, 40, y0, y1, -5, -3),
      box('Pared_compartida', -37.6, 37.6, 28.9, y0, -5, -2),
      box('Pared_arriba_izq', -30, -10, y1, y1+T, -5, 2),
      box('Pared_arriba_dcha', 10, 30, y1, y1+T, -5, 2)]      # centro libre: pestaña de la protoboard
for i, (cx, sx) in enumerate(((x0, -1), (x1, 1))):
    xs = sorted((cx, cx + sx*T))
    pb.append(box('Lateral_%d_abajo' % i, *xs, y0-T, ym-4, -5, 2))
    pb.append(box('Lateral_%d_arriba' % i, *xs, ym+4, y1+T, -5, 2))
    xs = sorted((cx + sx*T, cx - sx*L))
    pb.append(box('Esquina_%d_arriba' % i, *xs, y1, y1+T, -5, 2))
    pb.append(box('Esquina_%d_abajo' % i, *xs, y0-T, y0, -5, 2))
    # enganche de clic (u = hacia dentro de la protoboard)
    perfil = [(-1.2, -5), (0, -5), (0, 6.2), (0.8, 7.0), (0.8, 7.3), (0, 8.1), (-1.2, 8.1)]
    pol = doc.addObject('Part::Polygon', 'Perfil_clic_%d' % i)
    pol.Nodes = [V(cx - sx*u, ym - 3, z) for u, z in perfil]
    pol.Close = True
    ex = doc.addObject('Part::Extrusion', 'Clic_%d' % i)
    ex.Base, ex.DirMode, ex.Dir, ex.LengthFwd, ex.Solid = pol, 'Custom', V(0, 1, 0), 6, True
    pb.append(ex)

union = doc.addObject('Part::MultiFuse', 'PB_union')
union.Shapes = pb
contorno = box('PB_contorno', x0-T, x1+T, y0-T, y1+T, -6, 10)
redondo = doc.addObject('Part::Fillet', 'PB_contorno_redondeado')
redondo.Base = contorno
doc.recompute()
redondo.Edges = [(i, R, R) for i in (1, 3, 5, 7)]      # las 4 aristas verticales
protoboard = doc.addObject('Part::Common', 'Protoboard_redondeada')
protoboard.Base, protoboard.Tool = union, redondo

# --- chinchetas de arriba a las esquinas de la protoboard ---
for name, cx in (('Clone', x0 + 9), ('Clone001', x1 - 9)):
    c = obj(name); doc.recompute()
    b = c.Shape.BoundBox
    p = c.Placement
    p.Base = p.Base + V(cx - b.Center.x, (y1 + T - 0.5) - b.YMin, 0)
    c.Placement = p
doc.recompute()
# las de abajo no deben moverse con las de arriba
for name, cx, cy in (('Clone002', -26.5, -47.0), ('Clone003', 26.5, -47.0)):
    c = obj(name); b = c.Shape.BoundBox
    p = c.Placement
    p.Base = p.Base + V(cx - b.Center.x, cy - b.Center.y, 0)
    c.Placement = p
    doc.recompute()

final = doc.addObject('Part::MultiFuse', 'Soporte_UNO_protoboard')
final.Shapes = [obj('Support-without-text'), obj('Cut001'), obj('Todas_las_chinchetas'), protoboard]
final.Refine = True
doc.recompute()
S = final.Shape
print('SIN_RECALCULAR', [o.Label for o in doc.Objects if 'Touched' in o.State or 'Invalid' in o.State])

for o in doc.Objects:
    if 'Invalid' in o.State:
        print('INVALIDO', o.Label)
for n in ('Clone', 'Clone001', 'Clone002', 'Clone003'):
    b = obj(n).Shape.BoundBox
    print('CHINCHETA', n, round(b.Center.x, 1), round(b.Center.y, 1))
b = S.BoundBox
print('SOLIDOS', len(S.Solids), 'VALIDO', S.isValid(), 'CAJA', round(b.XLength, 1), round(b.YLength, 1), round(b.ZLength, 1))

def mesh(shape, name):
    MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.05, AngularDeflection=0.3).write(os.path.join(D, name))
mesh(S, 'Soporte_UNO_protoboard.stl')

def capa(z_corte, z0):
    faces = [Part.Face(w) for w in []]
    wires = S.slice(V(0, 0, 1), z_corte)
    f = Part.makeFace(wires, 'Part::FaceMakerBullseye')
    f.translate(V(0, 0, z0 - f.BoundBox.ZMin))
    return f.extrude(V(0, 0, 0.2))
plantilla = capa(-4.0, 0.0).fuse(capa(-1.0, 0.2))
print('PLANTILLA solidos', len(plantilla.Solids), 'alto', round(plantilla.BoundBox.ZLength, 2))
mesh(plantilla, 'Plantilla_2capas.stl')

# --- trozo de prueba: un lateral corto con su clic ---
trozo = protoboard.Shape.common(Part.makeBox(20, y1-y0+2*T+2, 20, V(x1-15, y0-T-1, -6)))
print('TROZO solidos', len(trozo.Solids), 'caja', round(trozo.BoundBox.XLength, 1), round(trozo.BoundBox.YLength, 1), round(trozo.BoundBox.ZLength, 1))
mesh(trozo, 'Prueba_clic_lateral.stl')

# --- choques: protoboard y soldaduras/componentes del UNO ---
pb = Part.makeBox(164, 55, 9.5, V(-82, y0 + G, -3))
print('CHOQUE protoboard', round(S.common(pb).Volume, 2))
for nombre, c in (('USB', Part.makeBox(16.6, 12, 12.2, V(-40.6, 5.7, -1.6))), ('corriente', Part.makeBox(14.2, 9, 11, V(-36.1, -23.6, 0)))):
    print('CHOQUE', nombre, round(S.common(c).Volume, 2))
for o in doc.Objects:
    if hasattr(o, 'Visibility'):
        o.Visibility = False
final.Visibility = True
doc.save()
sys.stdout.flush(); os._exit(0)
