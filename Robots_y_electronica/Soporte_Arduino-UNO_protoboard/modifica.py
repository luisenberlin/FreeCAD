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
ZL = -2.0                    # alto de los laterales; de ahi sale el clic
AC, GR, UNA = 16, 1.4, 1.35   # clic: ancho, grosor y cuanto pisa la protoboard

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
    pb.append(box('Lateral_%d' % i, *xs, y0-T, y1+T, -5, ZL))     # todo el lateral a la misma altura
    xs = sorted((cx, cx - sx*L))
    pb.append(box('Esquina_%d_arriba' % i, *xs, y1, y1+T, -5, 2))
    pb.append(box('Esquina_%d_abajo' % i, *xs, y0-T, y0, -5, 2))
    # enganche de clic (u = hacia dentro de la protoboard)
    perfil = [(-GR, ZL-0.2), (0, ZL-0.2), (0, 6.2), (UNA, 6.2+UNA), (UNA, 6.5+UNA), (0, 7.8+UNA), (-GR, 7.8+UNA)]
    pol = doc.addObject('Part::Polygon', 'Perfil_clic_%d' % i)
    pol.Nodes = [V(cx - sx*u, ym - AC/2, z) for u, z in perfil]
    pol.Close = True
    ex = doc.addObject('Part::Extrusion', 'Clic_%d' % i)
    ex.Base, ex.DirMode, ex.Dir, ex.LengthFwd, ex.Solid = pol, 'Custom', V(0, 1, 0), AC, True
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

C = 0.10                                   # holgura extra por lado
BX0, BX1, BG, TIP = -4.0, 22.0, 1.2, 25.75      # fleje: de, a, grosor; hasta donde entra el diente
TALADROS = [(-19.05, 24.13), (31.75, 8.89), (31.75, -19.05), (-20.32, -24.13)]
VERSION = 'v3'                             # subirla cada vez que cambien medidas
FUENTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
caja = lambda ax, bx, ay, by: Part.makeBox(bx-ax, by-ay, 6, V(ax, ay, -2))

def holgura(forma):                        # abre el hueco del Arduino sin tocar los pivotes
    hueco = caja(-36, 36, -Y, Y).cut(forma)
    copias = [hueco.translated(V(dx, dy, 0)) for dx in (-C, 0, C) for dy in (-C, 0, C) if dx or dy]
    corte = copias[0].fuse(copias[1:])
    for yc in (-1, 1):                     # esquinas rectas en el lado izquierdo
        corte = corte.fuse(caja(-X-C, -31.0, *sorted((yc*23.0, yc*(Y+C)))))
    for tx, ty in TALADROS:
        corte = corte.cut(Part.makeCylinder(1.7, 6, V(tx, ty, -2)))
    return forma.cut(corte)

def enganches(forma):                      # fleje horizontal de 26 mm sujeto por los dos extremos
    cara = Y + C
    for s_ in (-1, 1):
        ys = lambda a, b: sorted((s_*a, s_*b))
        a, b = ys(26.0, cara + BG + 0.8)   # quita el enganche viejo y abre la ranura
        forma = forma.cut(Part.makeBox(BX1-BX0, b-a, 12, V(BX0, a, -6)))
        a, b = ys(cara, cara + BG)
        fleje = Part.makeBox(BX1-BX0, b-a, 7, V(BX0, a, -5))
        u, z0 = cara - TIP, -0.92          # lo que sobresale; arranque a 45 grados
        pts = [(-0.4, z0), (0, z0), (u, z0+u), (u, z0+u+0.2), (0, 2.0), (-0.4, 2.0)]
        cable = Part.makePolygon([V(5, s_*(cara - d), z) for d, z in pts + pts[:1]])
        forma = forma.fuse([fleje, Part.Face(cable).extrude(V(8, 0, 0))])
    return forma

def marca(forma):                          # version grabada por detras, en el apoyo de arriba a la derecha
    letras = Part.makeWireString(VERSION, os.path.dirname(FUENTE) + '/', os.path.basename(FUENTE), 4.6, 0)
    caras = Part.makeCompound([Part.makeFace(w, 'Part::FaceMakerBullseye') for w in letras if w])
    b = caras.BoundBox
    caras.translate(V(-b.Center.x, -b.Center.y, 0))
    texto = caras.extrude(V(0, 0, 0.4))
    texto = texto.mirror(V(0, 0, 0), V(1, 0, 0))     # espejo: se lee al dar la vuelta
    texto.translate(V(30.4, 14.0, -5.0))
    hecho = forma.cut(texto)
    print('MARCA', VERSION, 'grabado mm3', round(forma.Volume - hecho.Volume, 2))
    return hecho

marco_ard, placa_logo = obj('Support-without-text').Shape, obj('Cut001').Shape
chin = lambda n: obj(n).Shape.copy()
def chincheta_marco(n, cx):                # las de arriba cuando no hay protoboard
    c = chin(n); b = c.BoundBox
    c.translate(V(cx - b.Center.x, 29.47 - b.YMin, 0))
    return c
abajo = [chin('Clone002'), chin('Clone003')]
VARIANTES = {
    'Soporte_UNO_basico': [],
    'Soporte_UNO_logo': [placa_logo],
    'Soporte_UNO_logo_chinchetas': [placa_logo] + abajo
        + [chincheta_marco('Clone', -26.5), chincheta_marco('Clone001', 26.5)],
    'Soporte_UNO_logo_protoboard': [placa_logo, protoboard.Shape],
    'Soporte_UNO_logo_protoboard_chinchetas': [placa_logo, protoboard.Shape] + abajo + [chin('Clone'), chin('Clone001')],
}
hechas = {}
for nombre, piezas in VARIANTES.items():
    forma = marco_ard.fuse(piezas).removeSplitter() if piezas else marco_ard.copy()
    forma = marca(enganches(holgura(forma))).removeSplitter()
    o = doc.addObject('Part::Feature', nombre)
    o.Label = nombre
    o.Shape = forma
    hechas[nombre] = o
    b = forma.BoundBox
    print('VARIANTE', nombre, 'solidos', len(forma.Solids), 'valido', forma.isValid(), 'caja', round(b.XLength, 1), round(b.YLength, 1), round(b.ZLength, 1))
final = hechas['Soporte_UNO_logo_protoboard_chinchetas']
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
for nombre, o in hechas.items():
    mesh(o.Shape, nombre + '.stl')

def capa(z_corte, z0):
    faces = [Part.Face(w) for w in []]
    wires = S.slice(V(0, 0, 1), z_corte)
    f = Part.makeFace(wires, 'Part::FaceMakerBullseye')
    f.translate(V(0, 0, z0 - f.BoundBox.ZMin))
    return f.extrude(V(0, 0, 0.2))
plantilla = capa(-4.0, 0.0).fuse(capa(-1.5, 0.2))
print('PLANTILLA solidos', len(plantilla.Solids), 'alto', round(plantilla.BoundBox.ZLength, 2))
mesh(plantilla, 'Plantilla_2capas.stl')

# --- trozo de prueba: un lateral corto con su clic ---
trozo = protoboard.Shape.common(Part.makeBox(20, y1-y0+2*T+2, 20, V(x1-15, y0-T-1, -6)))
print('TROZO solidos', len(trozo.Solids), 'caja', round(trozo.BoundBox.XLength, 1), round(trozo.BoundBox.YLength, 1), round(trozo.BoundBox.ZLength, 1))
mesh(trozo, 'Prueba_clic_lateral.stl')

marco = S.common(Part.makeBox(76, 59.8, 20, V(-38, -29.9, -6)))
print('MARCO solidos', len(marco.Solids), 'caja', round(marco.BoundBox.XLength, 1), round(marco.BoundBox.YLength, 1))
mesh(marco, 'Prueba_clic_arduino.stl')
entera = Part.makeBox(68.6, 53.0, 1.6, V(-34.3, -26.5, -2))
for tx, ty in TALADROS:
    entera = entera.cut(Part.makeCylinder(1.6, 1.6, V(tx, ty, -2)))
dientes = S.common(Part.makeBox(8, 53.0, 4, V(5, -26.5, -1.99)))
print('PLACA entera choca', round(S.common(entera).Volume, 3), '| diente pisa', round(26.5 - TIP, 2))

# --- choques: protoboard y soldaduras/componentes del UNO ---
pb = Part.makeBox(164, 55, 9.2, V(-82, y0 + G, -3))     # sin la zona que pisa el clic
print('CHOQUE protoboard', round(S.common(pb).Volume, 2))
for nombre, c in (('USB', Part.makeBox(16.6, 12, 12.2, V(-40.6, 5.7, -1.6))), ('corriente', Part.makeBox(14.2, 9, 11, V(-36.1, -23.6, 0)))):
    print('CHOQUE', nombre, round(S.common(c).Volume, 2))
placa = Part.makeBox(30, 53.4, 1.6, V(-34.3, -26.7, -2))
for tx, ty in TALADROS:
    placa = placa.cut(Part.makeCylinder(1.6, 1.6, V(tx, ty, -2)))
for dx in (-0.25, 0, 0.25):
    print('CHOQUE placa esquinas rectas', dx, round(S.common(placa.translated(V(dx, 0, 0))).Volume, 3))
print('PIVOTES', [round(S.common(Part.makeCylinder(1.4, 1.5, V(tx, ty, -2))).Volume, 2) for tx, ty in TALADROS])
for o in doc.Objects:
    if hasattr(o, 'Visibility'):
        o.Visibility = False
final.Visibility = True
doc.save()
sys.stdout.flush(); os._exit(0)
