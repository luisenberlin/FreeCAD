# Soporte Arduino UNO + protoboard

Soporte de una sola pieza para tener juntos un Arduino UNO y una protoboard de 830 puntos (Elegoo, 164 × 55 × 9,5 mm), y poder clavarlo en un corcho con chinchetas.

Parte de mi [soporte para la Zum de BQ](../Soporte_Arduino-BQzum/), que a su vez se basa en el de la Alhambra (de Obijuan).

<img src="preview/Soporte_UNO_logo_protoboard_chinchetas.stl.png" width="360">

**Estado:** versión `v3`. El marco del Arduino encaja perfecto con la Elegoo UNO R3 (53 mm de ancho; una placa de 54 mm no entra). Impreso el modelo con logo y protoboard: la sujeta bien.

<img src="Fotos/v3_soporte_protoboard.jpg" width="420">

*Versión `v3` impresa (logo y protoboard), con la placa y la protoboard.*

## Modelos a elegir

| Modelo | Logo | Protoboard | Chinchetas |
|---|---|---|---|
| `Soporte_UNO_basico.stl` | | | |
| `Soporte_UNO_logo.stl` | sí | | |
| `Soporte_UNO_logo_chinchetas.stl` | sí | | sí |
| `Soporte_UNO_logo_protoboard.stl` | sí | sí | |
| `Soporte_UNO_logo_protoboard_chinchetas.stl` | sí | sí | sí |

Se imprimen planos, sin soportes, en PLA con capa de 0,2 mm y 3 paredes. Con `Prueba_clic_lateral.stl` se puede comprobar antes el clic de la protoboard.

* Arduino abajo, con el USB a la izquierda; suelo abierto para las soldaduras y esquinas rectas a la izquierda.
* Dos enganches para el Arduino: un fleje horizontal de 26 mm con un diente que pisa la placa 0,75 mm.
* Protoboard arriba, con un clic en cada lado corto. Se mete inclinada: primero un extremo y después el otro.

## Cómo llegué hasta aquí

| Versión | Qué pasó |
|---|---|
| Plantilla de 2 capas | Las formas en planta encajaban. |
| 1.ª (sin marca) | Se rompieron los clics y las esquinas rectas no entraban. |
| 2.ª (sin marca) | La protoboard quedó perfecta, pero el Arduino bailaba. |
| `v3` | Menos holgura, enganches en fleje y pestaña de la protoboard más larga. |

| Plantilla | Contorno de las soldaduras |
|---|---|
| <img src="Fotos/plantilla_2capas.jpg" width="300"> | <img src="Fotos/contorno_soldaduras.jpg" width="300"> |

| 1.ª versión | Lo que había que ampliar |
|---|---|
| <img src="Fotos/v1_soporte.jpg" width="300"> | <img src="Fotos/v1_marcas.jpg" width="300"> |

| 2.ª versión | `v3`: marco del Arduino |
|---|---|
| <img src="Fotos/v2_soporte.jpg" width="300"> | <img src="Fotos/v3_marco_con_arduino.jpg" width="300"> |

La versión va grabada por detrás, en el apoyo de arriba a la derecha del Arduino. El script `modifica.py` genera el `.FCStd` y los STL a partir de una copia del soporte de la Zum.

<!-- catalogo:inicio -->

## Contenido de esta carpeta

| Vista previa | Fichero | Qué es | Fecha |
|---|---|---|---|
| <img src="preview/Soporte_UNO_protoboard.FCStd.png" width="120"> | `Soporte_UNO_protoboard.FCStd` | Diseño editable de FreeCAD. | 22/12/2026 |
| <img src="preview/Prueba_clic_lateral.stl.png" width="120"> | `Prueba_clic_lateral.stl` | Prueba de un lateral con su clic. Tamaño 18.0×61.6×14.2 mm. | 22/12/2026 |
|  | `modifica.py` | Script de FreeCAD que genera el diseño y los STL. | 22/12/2026 |
| <img src="preview/Soporte_UNO_basico.stl.png" width="120"> | `Soporte_UNO_basico.stl` | Solo el marco del Arduino. Tamaño 75.2×59.9×7.0 mm. | 24/12/2026 |
| <img src="preview/Soporte_UNO_logo.stl.png" width="120"> | `Soporte_UNO_logo.stl` | Marco con el logo. Tamaño 75.2×71.0×7.0 mm. | 24/12/2026 |
| <img src="preview/Soporte_UNO_logo_chinchetas.stl.png" width="120"> | `Soporte_UNO_logo_chinchetas.stl` | Marco con logo y chinchetas. Tamaño 75.2×97.5×7.0 mm. | 24/12/2026 |
| <img src="preview/Soporte_UNO_logo_protoboard.stl.png" width="120"> | `Soporte_UNO_logo_protoboard.stl` | Arduino y protoboard con logo. Tamaño 170.6×129.6×14.1 mm. | 24/12/2026 |
| <img src="preview/Soporte_UNO_logo_protoboard_chinchetas.stl.png" width="120"> | `Soporte_UNO_logo_protoboard_chinchetas.stl` | Arduino y protoboard con logo y chinchetas. Tamaño 170.6×156.1×14.1 mm. | 24/12/2026 |
| <img src="preview/Soporte_UNO_logo.3mf.png" width="120"> | `Soporte_UNO_logo.3mf` | Proyecto de Bambu Studio del modelo con logo. | 25/12/2026 |
| <img src="preview/Soporte_UNO_logo_protoboard.3mf.png" width="120"> | `Soporte_UNO_logo_protoboard.3mf` | Proyecto de Bambu Studio del modelo con logo y protoboard. | 25/12/2026 |
| <img src="preview/Soporte_UNO_logo_protoboard_chinchetas.3mf.png" width="120"> | `Soporte_UNO_logo_protoboard_chinchetas.3mf` | Proyecto de Bambu Studio del modelo completo, con chinchetas. | 25/12/2026 |

<!-- catalogo:fin -->
