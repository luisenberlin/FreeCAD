# Procedencia: diseños derivados de Obijuan

Muchos diseños de este repositorio parten de los tutoriales y modelos de **Obijuan**
(Juan González-Gómez, Academia de Robótica / Tutorial de FreeCAD). Este documento deja
constancia de cuál es el original y cuáles son las modificaciones propias.

Lo redactó Claude a partir de la estructura del repo (hashes SHA-1 de los archivos) y de los
comentarios del propietario; la columna «Relación» puede completarse a mano.

| Carpeta / archivo en este repo | Original (padre) | Relación |
|---|---|---|
| `Obijuan_y_tutoriales/Varios_obijuan/` (04-porta-moviles, bq-id-card-holder-robot-claw, wire-holder, Servo-position-dashboard, Domo) | Colección de modelos de Obijuan | **Originales de Obijuan**, guardados como referencia |
| `Obijuan_y_tutoriales/Domo_obijuan/02-domo-3D.fcstd` | Obijuan | Idéntico a `Obijuan_y_tutoriales/Varios_obijuan/Domo/02-domo-3D.fcstd` (mismo SHA-1) |
| `Robots_y_electronica/Chincheta/Servo-position-dashboard.fcstd` | `Obijuan_y_tutoriales/Varios_obijuan/Servo-position-dashboard.fcstd` | Copia idéntica; base del soporte de servo para tablero de corcho |
| `Robots_y_electronica/Soporte_servo/Servo-position-dashboard.fcstd` | `Obijuan_y_tutoriales/Varios_obijuan/Servo-position-dashboard.fcstd` | Copia idéntica usada como base de `servo_support.fcstd` (diseño propio) |
| `Robots_y_electronica/Chincheta/wire-holder.fcstd` | `Obijuan_y_tutoriales/Varios_obijuan/wire-holder.fcstd` | Copia idéntica |
| `Robots_y_electronica/Chincheta/wire-holder-luis.fcstd`, `wir-holder_grande.fcstd`, `stl/wire-holder_grande*.stl` | `Obijuan_y_tutoriales/Varios_obijuan/wire-holder.fcstd` | **Modificaciones propias** (versión grande y con soporte) |
| `Robots_y_electronica/Chincheta/` (board-clamp, corner-holder, portacables, pasacables…) | Tutoriales de Obijuan sobre soportes con chinchetas para corcho | Diseños propios siguiendo su idea (ver su README) |
| `Robots_y_electronica/Soporte_Arduino-BQzum/` | Modelo «Alhambra» de Obijuan (forma similar) | Dos modelos propios derivados (ver su README) |
| `Juegos_puzles_y_matematicas/Piezas_tetris/` | Curso con Obijuan (tarea de FreeCAD) | Ejercicio del curso, trabajo propio |
| `Obijuan_y_tutoriales/00_Proyectos3D/Tutorial/` (`obijuan-academy-logo*`, `T35-ej3…`) | Tutoriales de Obijuan | Ejercicios del tutorial |

## Duplicados dentro del repo (conservados a propósito)
Las copias idénticas (mismo SHA-1) de `Servo-position-dashboard.fcstd`, `wire-holder.fcstd`/`.stl` y
`02-domo-3D.fcstd` **no se han borrado**: dejan constancia de qué original parte cada proyecto.

## Copias fuera del repo
En `~/MAKER` (antes `~/Impresora3D`) se eliminaron 17 archivos idénticos a los de este repo
(PrintBot Evolution, zum_bt_328, soporte maletero…). Detalle en `~/MAKER/_Catalogo/borrados_paso2.txt`.
