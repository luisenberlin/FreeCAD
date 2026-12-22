# Soporte Arduino UNO + protoboard de 830 puntos (chinchetas)

## Para qué
Tener el Arduino y la protoboard en una sola pieza, clavada al corcho, para que no se mueva el montaje.

## Qué es
Copia de `Soporte_BQ-Zum` (modelo chincheta) modificada en FreeCAD. El original no se toca.

- **Arduino UNO**, USB a la izquierda, pines digitales arriba. Huecos abiertos para el USB-B y la toma de corriente.
- **Protoboard Elegoo 830** (164 × 55 × 9,5 mm) encima, centrada respecto al Arduino, compartiendo pared.
- **Hueco de la protoboard:** 164,6 × 55,6 mm (0,3 mm de holgura por lado).
- **Sujeción:** la pared compartida y topes en L en las esquinas, de unos 5 mm de alto. El centro de los otros lados queda libre para los enganches.
- **Base** de la zona de la protoboard abierta, como el marco del Arduino, para gastar menos plástico.
- **Chinchetas:** dos en las esquinas de arriba de la protoboard y dos abajo en el Arduino.
- **Texto:** se conserva «CEPA Sierra Norte»; se quita el de arriba.
- **Tamaño:** 170,6 × 156,1 × 13,1 mm, chinchetas incluidas (tras la revisión 2); cabe en una Bambu Lab P2S, para la que están laminados los `.gcode.3mf`.

## Opciones consideradas
1. **Modificar el modelo de chincheta en FreeCAD (elegida):** mantiene el estilo y sigue siendo editable.
2. Redibujar en OpenSCAD: medidas más fáciles de cambiar, pero se pierde la continuidad con los archivos anteriores.

## Fuera de alcance
Tapa, soporte para pilas y unión de varias protoboards dentro del mismo soporte.

## Comprobaciones antes de darlo por bueno
- El modelo del UNO colocado en el soporte no choca con las paredes y sus taladros coinciden con los pivotes.
- El STL es una sola pieza cerrada.
- Antes de la pieza entera, imprimir una plantilla de 2 capas (0,4 mm) de todo el soporte, con las esquinas de la placa y la protoboard y los pivotes.

## Añadido tras la aprobación
- **Soldaduras del UNO:** el suelo bajo la placa queda abierto; solo hay cuatro apoyos en los taladros (bajan hasta 2,65 mm; el suelo tiene 3 mm).
- **Enganches de la protoboard:** sin paredes largas en el lado libre ni en los lados cortos.

## Revisión 2 (antes de la primera impresión)
- Apoyos del Arduino más grandes (57-77 mm² cada uno).
- Protoboard: laterales cortos con pared, un tramo de pared en el centro del lado largo libre, paredes de 3 mm y esquinas exteriores redondeadas (R 5,5).
- Un enganche de clic en cada lateral corto. Alto total: 13,1 mm; tamaño 170,6 × 156,1 mm.
- Pivotes sin cambios; se revisan después de imprimir la prueba.
- El tramo de pared del lado largo libre va partido en dos (20 mm cada uno, 20 mm libres en el centro) por la pestaña de la protoboard.

## Revisión 3 (tras imprimir la plantilla, 22/12/2026)
- El hueco bajo el Arduino sigue el contorno marcado sobre la foto de la placa real, dejando libres las soldaduras. Protoboard sin cambios.
