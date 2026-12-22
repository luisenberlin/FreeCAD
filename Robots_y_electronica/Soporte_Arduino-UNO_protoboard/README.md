# Soporte Arduino UNO + protoboard

Soporte de una sola pieza para tener juntos un Arduino UNO y una protoboard de 830 puntos (Elegoo, 164 × 55 × 9,5 mm), y poder clavarlo en un corcho con chinchetas.

Parte de mi [soporte para la Zum de BQ](../Soporte_Arduino-BQzum/), que a su vez se basa en el de la Alhambra (de Obijuan).

<img src="preview/Soporte_UNO_protoboard.stl.png" width="360">

**Estado:** en pruebas. Impresa la plantilla de 2 capas (las formas en planta encajan); el soporte completo se está imprimiendo.

* Arduino abajo, con el USB a la izquierda y huecos para el USB y la alimentación.
* Suelo abierto bajo la placa para las soldaduras, con un marco ampliado alrededor de las soldaduras (Elegoo UNO R3).
* Protoboard arriba, con un clic en cada lado corto.
* Tamaño: 170,6 × 156,1 × 13,1 mm.

## Plantilla de prueba

| Plantilla impresa con la placa | Contorno de las soldaduras |
|---|---|
| <img src="foto_plantilla.jpg" width="300"> | <img src="foto_contorno_soldaduras.jpg" width="300"> |

Sobre la segunda foto marqué (en magenta) hasta dónde podía ampliarse el hueco bajo la placa.

## Cómo probarlo

1. `Plantilla_2capas.stl` (0,4 mm): comprueba las medidas en planta, los pivotes y los apoyos.
2. `Prueba_clic_lateral.stl`: un lado corto a altura completa, para ver cuánto aprieta el clic.
3. `Soporte_UNO_protoboard.stl`: la pieza entera.

El script `modifica.py` genera el `.FCStd` y los STL a partir de una copia del soporte de la Zum.

<!-- catalogo:inicio -->

## Contenido de esta carpeta

| Vista previa | Fichero | Qué es | Fecha |
|---|---|---|---|
| <img src="preview/Soporte_UNO_protoboard.FCStd.png" width="120"> | `Soporte_UNO_protoboard.FCStd` | Diseño editable de FreeCAD. | 22/12/2026 |
| <img src="preview/Soporte_UNO_protoboard.stl.png" width="120"> | `Soporte_UNO_protoboard.stl` | Soporte completo. Tamaño 170.6×156.1×13.1 mm. | 22/12/2026 |
| <img src="preview/Plantilla_2capas.stl.png" width="120"> | `Plantilla_2capas.stl` | Plantilla de prueba de 2 capas (0,4 mm). | 22/12/2026 |
| <img src="preview/Prueba_clic_lateral.stl.png" width="120"> | `Prueba_clic_lateral.stl` | Prueba de un lateral con su clic. Tamaño 18.0×61.6×13.1 mm. | 22/12/2026 |
|  | `modifica.py` | Script de FreeCAD que genera el diseño y los STL. | 22/12/2026 |
|  | `DISEÑO.md` | Decisiones del diseño. | 22/12/2026 |
|  | `PLAN.md` | Plan de trabajo. | 22/12/2026 |
|  | `Soporte_UNO_protoboard.gcode.3mf` | Pieza entera laminada para Bambu Lab P2S (PLA, capa 0,2 mm). | 22/12/2026 |
|  | `Plantilla_2capas.gcode.3mf` | Plantilla laminada para Bambu Lab P2S (PLA, capa 0,2 mm). | 22/12/2026 |
|  | `Prueba_clic_lateral.gcode.3mf` | Prueba del clic, laminada para Bambu Lab P2S (PLA, capa 0,2 mm). | 22/12/2026 |
| <img src="foto_plantilla.jpg" width="120"> | `foto_plantilla.jpg` | Foto de la plantilla impresa con la placa. | 22/12/2026 |
| <img src="foto_contorno_soldaduras.jpg" width="120"> | `foto_contorno_soldaduras.jpg` | La misma foto con el contorno marcado. | 22/12/2026 |

<!-- catalogo:fin -->
