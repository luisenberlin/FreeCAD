# Plan: soporte UNO + protoboard

Diseño: `DISEÑO.md`. Coordenadas del modelo original: placa en X ±34,59, Y ±26,97; apoyo en z = -2; base en z = -5.

1. **Copiar** `Soporte_BQ-Zum_conTexto.FCStd` a `Soporte_UNO_protoboard.FCStd`; todo se hace en la copia mediante `modifica.py`.
2. **Arduino:** `Bottom-cutout` = hueco completo con 4 apoyos en los taladros; `Sketch003` = solo huecos de USB (Y 4,5…19) y corriente (Y -25…-13,5); taladros sin cambios.
3. **Protoboard:** hueco 164,6 × 55,6 desde Y = 29,97; suelo abierto z -5…-3; topes en L de 8 × 2 mm hasta z = 2.
4. **Chinchetas y texto:** quitar texto superior; subir las dos chinchetas de arriba a las esquinas de la protoboard.
5. **Exportar** `Soporte_UNO_protoboard.stl` y `Plantilla_2capas.stl` (capa 1 = corte en z -4, capa 2 = corte en z -1).
6. **Comprobar:** un solo sólido; sin choque con las soldaduras ni con una protoboard de 164 × 55 × 9,5; vista cenital revisada.
