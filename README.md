# CLAWS OF WAR (antes «Garra de Guerra»)

Juego casual móvil con anuncios: tablero con dados + máquina de garra para reclutar soldados + asalto automático a fuertes de los Metalos (Humanos contra Metalos). Proyecto independiente (no comparte nada con otros juegos).

## Jugar online
https://adrianmmanzo84-eng.github.io/Garraguerra/ (GitHub Pages, rama `main`; se actualiza solo con cada push).

## Cómo correrlo
Es HTML/JS sin compilar. Desde esta carpeta:

    python3 -m http.server 8130

y abrí http://localhost:8130/ . Todo es local (Matter.js y tipografías incluidas), no necesita internet.

## Estructura
- `index.html`: tablero y flujo de la operación (página principal). Carga la garra y el asalto en iframes (`?embed=1`) y habla con ellos por `postMessage`.
- `garra/`: máquina de garra (Matter.js).
- `asalto/`: combate horizontal 1280×720, zonas (desierto, nieve, selva, ciudad, luna) en `assets/z_*`.
- `assets/`: arte del tablero e interfaz.
- `herramientas/`: scripts de recorte de arte y pruebas automáticas con Playwright (Python).

## Estado
Operación completa jugable: rival robot, Cuartel general con medallas, anuncios simulados, vehículos, emboscadas con riesgo, zonas y tutorial. Quedan: quitar botones de prueba («+200 medallas», «Desbloquear todo»), anuncios reales, empaquetado móvil, balance con jugadores reales.


## Publicar como app
- **Web instalable (PWA):** servido por https (GitHub Pages) el celular ofrece «Agregar a pantalla de inicio». `manifest.webmanifest`, íconos y `sw.js` (modo sin conexión).
- **Pruebas ocultas:** los botones de prueba solo aparecen con `?debug=1` (`?debug=0` los apaga).
- **App de Android (Capacitor + AdMob):** `android/` + `capacitor.config.json` (paquete provisorio `com.clawsofwar.game`, vertical). `npm install`, `npm run android` (copia el juego a `www/` y sincroniza). Requiere Node 24 para el CLI de Capacitor. El APK de prueba lo compila GitHub Actions (`.github/workflows/android.yml`) y queda en Releases «android-prueba».
- **Anuncios:** `ads.js` conecta `window.ClawsAds.showRewarded(onReward,onFail)` con AdMob (consentimiento UMP incluido). Hoy usa anuncios de PRUEBA de Google. Para producción: en `ads.js` poner `test:false` y el ID de la unidad con recompensa; en `android/app/src/main/AndroidManifest.xml` reemplazar el ID de aplicación de prueba ya está puesto el real (`ca-app-pub-1091044770003687~7118697139`); los anuncios siguen de prueba hasta poner `test:false` en `ads.js`.
- **Política de privacidad:** `privacidad.html` (completar el correo de contacto). URL en Pages: `/privacidad.html`.

- **Anuncios reales:** el flujo «Release» pone `test:false` solo en el AAB para Play. En el repositorio y en el APK de prueba `ads.js` queda en `test:true`.
