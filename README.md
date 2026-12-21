# CLAWS OF WAR (antes «Garra de Guerra»)

Juego casual móvil con anuncios: tablero con dados + máquina de garra para reclutar soldados + asalto automático a fuertes de los Metalos (Humanos contra Metalos). Proyecto independiente (no comparte nada con otros juegos).

## Jugar online
https://adrianmmanzo84-eng.github.io/Garraguerra/ (GitHub Pages, rama `main`; se actualiza solo con cada push).

## Cómo correrlo
Es HTML/JS sin compilar. Desde esta carpeta:

    python3 -m http.server 8130

y abrí http://localhost:8130/ . La garra usa Matter.js 0.19 desde cdnjs (necesita internet).

## Estructura
- `index.html`: tablero y flujo de la operación (página principal). Carga la garra y el asalto en iframes (`?embed=1`) y habla con ellos por `postMessage`.
- `garra/`: máquina de garra (Matter.js).
- `asalto/`: combate horizontal 1280×720, zonas (desierto, nieve, selva, ciudad, luna) en `assets/z_*`.
- `assets/`: arte del tablero e interfaz.
- `herramientas/`: scripts de recorte de arte y pruebas automáticas con Playwright (Python).

## Estado
Operación completa jugable: rival robot, Cuartel general con medallas, anuncios simulados, vehículos, emboscadas con riesgo, zonas y tutorial. Quedan: quitar botones de prueba («+200 medallas», «Desbloquear todo»), anuncios reales, empaquetado móvil, balance con jugadores reales.
