# GARRA DE GUERRA – Pedido de arte: fuertes nuevos

Mirá primero **«Guia fuerte nuevo.png»**: muestra dónde va cada pieza en la pantalla del asalto.

## El problema que hay que resolver
En el asalto, soldados y robots caminan por una **franja de 5 carriles** de unos 160 px de alto: la parte de abajo de la pantalla, entre la **línea del fondo** y la **línea del frente**. Hoy los fuertes y las murallas están dibujados encima de esa franja, así que los robots parecen caminar por arriba de las paredes.

La regla nueva: **ningún edificio ocupa la franja de los carriles.**
- Los edificios se apoyan **sobre la línea del fondo**, detrás de todos.
- Lo único que puede quedar en la franja es piso plano (explanada, huellas, escombros bajos) y un **pilar delantero bajo**, que se dibuja delante de todos.
- Los robots salen de un **portón grande abierto**, bajan por una explanada y avanzan hacia la izquierda.

## Requisitos para todas las imágenes
- PNG con **fondo transparente real** (sin gris ni cuadritos dibujados).
- Mismo estilo de siempre: caricatura arcade de los 90, contorno negro grueso, colores planos con sombra simple.
- **Vista lateral con una leve vista 3/4 desde el frente**, igual que el arte actual del asalto. El frente del fuerte (con el portón) **mira a la IZQUIERDA**, hacia nuestros soldados.
- **La base de cada pieza es una línea horizontal recta** en el borde de abajo de la imagen: nada de pasto, sombras ni escombros que sobresalgan por debajo. Así se apoya justo sobre la línea del fondo.
- Sin texto ni letras. Las calaveras y estrellas sí se permiten.
- **Mismo encuadre y tamaño en los 3 estados** de cada pieza: sano, dañado y destruido tienen que encimarse exactamente. Solo cambia el daño, nunca la forma ni la posición.
- Tamaño de entrega: **el doble** del tamaño en juego indicado.
- Si van varias piezas en una lámina, dejá al menos 40 px de aire entre ellas.

---

## A. Edificio principal (fondo derecha) – 3 fuertes × 3 estados = 9 imágenes
Tamaño en juego: **540 × 380 px**.
- **Portón grande abierto** en la parte de abajo, a la izquierda o al centro: unos 230 px de ancho × 190 px de alto, con el umbral sobre la base.
  - Hoja levantada o corrida a un costado, guías o rieles.
  - Luces de advertencia amarillas a los lados.
  - Interior **muy oscuro** (casi negro, con alguna luz roja al fondo), para que los robots aparezcan desde adentro.
- Detrás o arriba del portón: el resto del edificio (techo, torreta, antenas, chimeneas). Todo por **encima** de la base.

| Fuerte | Estilo |
|---|---|
| 1 – Campamento | Búnker de sacos de arena y troncos con techo de chapa y red de camuflaje. Portón de madera reforzada con chapa, levantado. Torrecita de vigía. |
| 2 – Base de hormigón | Dos pisos de hormigón gris con franjas amarillas y negras. Portón de hangar enrollable levantado. Antena de radio y reflector. |
| 3 – Fortaleza del jefe | Acero oscuro remachado con una calavera robot grande sobre el portón. Portón de garaje gigante con dientes, abierto. Chimeneas con humo y luces rojas. |

Estados:
1. **Sano.**
2. **Dañado:** agujeros, chapas dobladas, humo, fuego chico. El portón sigue abierto.
3. **Destruido:** ruina humeante, techo caído, portón derrumbado. Con la misma base, y más bajo (que no pase de 200 px de alto).

## B. Explanada / rampa (en el piso) – 3 imágenes, una por fuerte
Tamaño en juego: **420 × 170 px**.
- Va **plana sobre el suelo**: un trapecio de tierra apisonada (fuerte 1), hormigón con franjas (fuerte 2) o placas de acero (fuerte 3).
- Sale del portón y se ensancha hacia el frente.
- **Sin objetos altos**: solo marcas, huellas de oruga, aceite, flechas pintadas sin letras. Los robots caminan por encima, así que tiene que verse como piso.

## C. Muralla-portón (en medio del campo) – por fuerte: 2 piezas × 3 estados
Es la defensa que los soldados destruyen antes de llegar al edificio. Se arma con **dos piezas separadas**, con el paso libre en el medio:

| Pieza | Tamaño en juego | Qué es |
|---|---|---|
| C1 Torre trasera | 130 × 300 px | Torre alta, base sobre la línea del fondo. Incluye la reja o barrera **levantada** (abierta) en el lado que da al paso. Puede llevar una tronera o un nido de torreta arriba. |
| C2 Pilar delantero | 110 × 130 px | Pilar bajo y grueso (bloque de hormigón, sacos, poste con luz), base sobre la línea del frente. **No más alto que 130 px**, porque tapa a los que pasan por delante. |

Estilo según el fuerte: madera y sacos (1), hormigón con franjas (2), acero con calavera (3).

Estados de C1 y C2:
1. **Sano.**
2. **Dañado.**
3. **Destruido:** escombros bajos, hasta 70 px de alto, con la misma base.

Total de C: 3 fuertes × 2 piezas × 3 estados = **18 imágenes**.

## D. Extras (prioridad 2)
| Pieza | Tamaño en juego |
|---|---|
| Brillo rojo / humo saliendo del portón cuando aparece un robot (2 cuadros) | 230 × 190 |
| Derrumbe del edificio: 3 cuadros (empieza a caer, nube de polvo, polvo disipándose) | 540 × 380 |
| Escombros sueltos para el piso (3 variantes, bajos, hasta 40 px de alto) | 120 × 40 |

---

**Total:** 30 imágenes principales (A 9 + B 3 + C 18) y unas 8 extras.

**Lo más importante:** base recta abajo, portón abierto mirando a la izquierda, y los 3 estados de cada pieza con el mismo encuadre.
