---
name: carrusel
description: Crea carruseles de TikTok de Merenta («En qué gasto mi sueldo siendo X en Y») listos en Canva. Escribe el guion pensado para generar comentarios (sueldos discutibles, opiniones polémicas, detalles escondidos, veredicto ¿ME RENTA?) y rellena la plantilla maestra de Canva; el usuario solo cambia los fondos. Úsala cuando pidan un carrusel, un TikTok, ideas para TikTok o /carrusel.
---

# /carrusel — Carruseles de TikTok en Canva

Entrada: una idea libre («enfermera en Sevilla, 1600 €, modo picante»), varias, o nada.
Salida: un diseño de Canva copiado de la maestra con todos los textos y tarjetas rellenos y fondos provisionales,
más el texto del post, los hashtags, un comentario para fijar y una idea de foto por slide.
El usuario cambia los fondos, descarga y publica. Todo en español.

## Configuración (primera vez)

Esta skill usa una plantilla de Canva propia. Antes de usarla, crea o copia tu maestra en Canva con 7 páginas
(portada, 1 movimiento, 2 movimientos, 3 movimientos, presupuesto + 2 compactas, ¿ME RENTA?, final) y
sustituye estos marcadores por tus IDs en este archivo:

- `<MAESTRA_ID>`: ID de tu diseño maestra.
- `<SELLO_TE_RENTA>`, `<SELLO_ESPERA>`, `<SELLO_NO_TE_RENTA>`: imágenes de veredicto (o quítalas si no usas ¿ME RENTA?).
- `<FONDO_PROVISIONAL>`: fondo gris de relleno.
- `<CAPTURA_INICIO>`: captura de la app para el slide final.
- `<TARJETA_COMPARTIR>`: tarjeta de «compartir resultados» de la app, si la usas.

Las rutas de `mapa.py` son relativas a la carpeta de esta skill. Los guiones se guardan en `marketing/tiktok/`
de tu proyecto.

## Flujo

1. **Idea.** Si no hay idea, propón 3 (persona + profesión + ciudad + sueldo + tono + el ángulo polémico en una
   frase) y espera a que elija. Antes, lee los 5 guiones más recientes de `marketing/tiktok/` para no repetir
   personas ni chistes.
2. **Guion en el chat** con el formato de abajo, con las cuentas comprobadas. Espera OK o cambios (si el usuario
   dijo «hazlo directamente», no esperes).
3. **Canva**: monta el diseño (sección Canva). El OK al guion es la aprobación para guardar el diseño.
4. **Revisa** las miniaturas que devuelve cada edición: nada solapado, nada cortado, nada fuera de la zona segura.
5. **Guarda el guion** en `marketing/tiktok/AAAA-MM-DD-<slug>.md` (guion + enlace de Canva + texto del post).
6. **Entrega** el enlace y el checklist del final.

## Estructura del carrusel (lo que funciona en las referencias)

9–12 slides; más slides = más tiempo deslizando = más retención.

| #     | Página maestra | Qué lleva                                                                  |
| ----- | -------------- | -------------------------------------------------------------------------- |
| 1     | 1 portada      | Gancho + tarjeta «Nómina» con el sueldo                                    |
| 2…N-2 | 2, 3, 4 o 5    | 5–8 categorías. Mezcla layouts; al menos un presupuesto «Superado»         |
| N-1   | 6 ¿ME RENTA?   | Opcional (recomendado): compra absurda + veredicto                         |
| N     | 7 final        | Tarjeta de resultados de la app («Compartir resultados») de fondo + CTA: «La app con la que gestiono mis gastos se llama Merenta…» |

Ganchos (varía; el sueldo entre paréntesis ya es cebo):

- `En qué gasto mi sueldo siendo {profesión} en {ciudad} 😗\n({sueldo} € al mes)`
- `Cómo gestionamos los gastos de casa con un solo sueldo ({sueldo} €)\n(viviendo 4 en {ciudad})`
- `En qué gasto mi sueldo de {profesión} con {edad} años ({sueldo} €) 🫣`
- `Mi pareja y yo ganamos {sueldo} € entre los dos y así se nos va 😅`

Slides de categoría: título `Categoría: -X€` + salto de línea + comentario con opinión (≤ 90 caracteres) y
**un** emoji al final. Es el comentario lo que genera discusión, no el número.

Final: CTA suave, nunca «descárgala ya». Variantes: «…se llama Merenta, por si alguien la necesita 😊»,
«Todo esto lo apunto en Merenta, por si a alguien le sirve 🙌».

## Playbook de comentarios

1. **Sueldo discutible**: un sueldo que la gente quiera corregir (ingeniero con 1400 €, policía con 6200 €,
   albañil con 4400 €).
2. **Opinión polémica** en el comentario de una categoría: colegio privado vs. público, seguro médico privado,
   fumar los dos, peluquería y uñas cada semana, guardería del perro, iPhone a plazos, «18 € la copa es normal»,
   entrenador personal «para obligarnos a ir», comer fuera a diario, regalo caro a la suegra.
3. **Detalle escondido** en una tarjeta para que lo comenten: OnlyFans 5,99 € entre Netflix y HBO, «Tarot» en
   Ocio, «Lotería 80 €» en Ahorro, «Claude 22 €» en Suscripciones. Uno por carrusel como mucho.
4. **Presupuesto superado** visible: «Superado · 120 %».
5. **Contradicción**: dice que ahorra y luego 400 € en uñas; «intento comprar marca blanca» y 900 € en comida.
6. **Error a propósito** (solo en tono erróneo): una suma que no cuadra o un % imposible, detectable a simple vista.
   Máximo 1–2 por carrusel y apúntalo en el guion como intencionado.
7. **¿ME RENTA?** con una compra absurda para el sueldo (jetski, Rolex, reforma de 30 000 €, viaje a Japón en
   business): la gente discute el veredicto y de paso ve la app.
8. **Series**: el mismo personaje en varios posts cambiando cifras (lo que hace la cuenta con más visitas).

Tonos:

- **creíble**: números realistas, polémica suave.
- **exagerado**: cifras infladas pero posibles (900 € en comida para dos).
- **picante**: opiniones que dividen y un detalle escondido.
- **erróneo**: errores de cuentas a propósito para que corrijan en comentarios.
- **ilógico**: decisiones absurdas contadas con total normalidad (sueldo de 1100 € y 300 € de sushi).

Límites (no negociables):

- Nada contra colectivos (origen, religión, género, orientación, política) ni personas reales identificables.
- Ideas de foto sin caras reconocibles ni niños.
- Marcas solo como nombre y emoji en la tarjeta, nunca logos ni afirmaciones falsas sobre ellas
  (precios, «X ha subido un 30 %»).
- Ni consejos de inversión ni productos financieros concretos. Si sale ¿ME RENTA?, el aviso legal se queda.
- Recuerda siempre al usuario que active «Contenido comercial» al publicar (es publicidad de la propia app).

## Reglas de números

- Tarjetas: `−320,00 €` (signo menos U+2212, coma decimal, espacio antes de €). Ingresos `+6200,00 €`.
- Títulos: `Ropa: -530€`.
- Las tarjetas de un slide suman el importe del título y ahorro final = sueldo − suma de todas las categorías,
  salvo error intencionado del tono erróneo. Haz las sumas por escrito en el guion.
- Presupuesto: % = gastado / límite.
  - < 80 %: `● Vas bien · 62 %`, sub `Te quedan X €`, color texto y barra `#15803D`.
  - 80–100 %: `● Cerca del límite · 87 %`, sub `Te quedan X €`, texto `#B45309`, barra `#FF6A13`.
  - > 100 %: `● Superado · 120 %`, sub `Te has pasado X €`, texto y barra `#DC2626`, barra llena.
  - `Quedan N días` (mismo N en todo el carrusel).
- Nombre de tarjeta ≤ 15 caracteres; subtítulo `Categoría · Banco` (o `· Revolut`, `· Efectivo`) ≤ 22.
- Emojis clásicos (🛒 🏠 🎉 🍻 🛵 💅 😅 🥲 🤡…). Evita los muy nuevos (🪩, 😮‍💨, 🫠): puede que Canva no los pinte. Evita también los muy claros (🦴, 🥚): casi no se ven
  sobre el círculo crema.

## Formato del guion (en el chat)

```
Persona: Lucía, enfermera, Sevilla · Sueldo 1600 € · Tono: picante · 10 slides
1 [portada] En qué gasto mi sueldo siendo enfermera en Sevilla 😗 (1600 € al mes) | 💶 Nómina · Salario · Banco · +1600,00 €
2 [1mov] Alquiler: -550€ / Comparto piso con dos más y aun así 😭 | 🏠 Alquiler · Vivienda · Banco · −550,00 €
3 [presupuesto] Comida: -310€ / … | 🛒 Comida 310 € de 250 € · Superado · 124 % · Te has pasado 60 € | 🧺 Mercadona −240,00 € | 🥖 Lidl −70,00 €
…
9 [me-renta] … | MOTO DE SEGUNDA MANO · 4.500 € | ¡NO TE RENTA! | razón
10 [final] +312,00 €
Cuentas: 550 + 310 + … = 1288 → 1600 − 1288 = 312 ✔
Fotos: 1 espejo de ascensor sin cara · 2 salón de piso compartido · …
Post: <texto corto + 3–5 hashtags>
Comentario fijado: <pregunta que invite a opinar>
```

## Canva

IDs fijos:

- Maestra: `<MAESTRA_ID>` («MAESTRA · Carrusel TikTok Merenta (no tocar)»). No la edites salvo para mejorarla.
- Páginas de la maestra: 1 portada · 2 un movimiento · 3 dos movimientos · 4 tres movimientos ·
  5 presupuesto + 2 movimientos compactos · 6 ¿ME RENTA? · 7 final.
- Sellos ¿ME RENTA?: ¡TE RENTA! `<SELLO_TE_RENTA>` · ESPERA… `<SELLO_ESPERA>` · ¡NO TE RENTA! `<SELLO_NO_TE_RENTA>`
  (la maestra trae NO TE RENTA). Fondo provisional `<FONDO_PROVISIONAL>`.
  Tarjeta de compartir resultados en español (fondo del slide final): `<TARJETA_COMPARTIR>` (1600×2000 PNG, subida el 2026-11-27).
  Es la imagen que genera la app con «Compartir resultados» (fondo naranja, «Este mes he ahorrado X €», «el 98 % de
  lo que he ingresado», «Hecho con Merenta · merentapp.com» y badges). El importe es fijo en la imagen: cada
  carrusel necesita una tarjeta con su mes (ver «Final» más abajo).
  La captura de Inicio `<CAPTURA_INICIO>` ya no se usa en el final.
  Si algún asset desaparece, súbelo otra vez desde `assets/` (create-upload-url + POST de bytes crudos).

Pasos:

1. `merge-designs` con `type: create_new_design`, `title: "Carrusel · <persona> · AAAA-MM-DD"` y **una sola**
   operación `insert_pages` con `source: {type: design, design_id: <MAESTRA_ID>, page_numbers: [...]}` en el orden
   del guion. Las páginas repetidas valen (p. ej. `[1,2,5,3,2,4,5,2,6,7]`). Varias operaciones en una llamada fallan.
2. `read-design` del nuevo diseño con `fields: [design_content]` y `open_transaction: true`. La respuesta
   suele ser demasiado grande y se guarda en un archivo: resúmela con
   `python3 -I <carpeta-de-la-skill>/mapa.py <archivo>`, que imprime el `transaction_id` y, por página, cada
   elemento ordenado por `top` con su tipo, tamaño y texto. El locator es `<id de página>-<id de elemento>`.
   Los IDs cambian en cada copia: identifica cada elemento por tipo, tamaño y `top` (abajo).
3. Por página, **una** llamada a `edit-design` con todas sus operaciones:
   - Título: `replace_text`. Está anclado abajo y crece hacia arriba, no hace falta moverlo.
   - Tarjetas: `replace_text` en emoji, nombre, subtítulo e importe. Las tarjetas van por `top` ascendente.
   - `replace_speaker_notes` con `📷 Foto: <idea>` (el usuario la ve en Notas al cambiar el fondo).
   - Presupuesto: barra de relleno = el rectángulo de 22 px de alto que no es el fondo (el fondo mide 824 de
     ancho). `resize_element` con `width = 824 × min(%, 100) / 100` (mínimo 30) y `height: 22`, y
     `recolor_element` con el color del estado. Cambia también el color del subtítulo y del texto de estado
     con `format_text`. Si sobran movimientos compactos, borra sus 6 elementos (rect, círculo, emoji, nombre,
     sub, importe).
   - ¿ME RENTA?: etiqueta en MAYÚSCULAS (`COSA · PRECIO`), razón de 1–2 líneas con números del personaje, y si el
     veredicto no es «no», `update_fill` del elemento imagen del sello con el asset que toque y, en la misma
     llamada, `crop_media` con `left: -1, top: 0, width: 768, height: 239` (si no, Canva le mete zoom y corta las
     esquinas del sello).
   - Final: sustituye el fondo por la tarjeta de compartir resultados (`update_fill` con su asset). El importe ya
     sale en la tarjeta, así que el `replace_text` del importe es opcional; el CTA se puede variar. Ojo: la tarjeta
     tiene el importe en la app que la genera. Si el importe no coincide con el guion, no se puede editar dentro
     de la imagen: genera una tarjeta nueva en la app con ese mes o usa la captura como plan B.
   - Si un slide necesita otra cosa (2 tarjetas en una página de 3…), usa la página maestra adecuada en el paso 1
     en vez de borrar.
4. Tras la última página, `edit-design` con `finalize: commit`.
5. Enlace para el usuario: `urls.edit_url` del resultado de merge o de `design_metadata`.

Elementos por página (copias de la maestra):

- **Portada**: título (58 px, blanco, termina en y=1000) + tarjeta 904×194 en y=1050: círculo 118, emoji (60),
  nombre (40 negrita), sub (34 gris), importe (46 verde `#15803D`, left 662).
- **1/2/3 movimientos**: título (56 px, termina en y=740) + tarjetas 904×194 desde y=790 cada 214 px; importe rojo
  `#DC2626`.
- **Presupuesto**: título + tarjeta 904×280 en y=790 (nombre, sub de color, importe `520 €` en left 662 top 836,
  `de 600 €` en top 896, barra en top 972, estado en left 128 top 1012, `Quedan 12 días` en left 552) + 2 tarjetas
  compactas 796×160 en y=1090 y y=1270 (círculo 96, emoji 48, nombre 36, sub 30, importe 40).
- **¿ME RENTA?**: título (termina en y=740) + tarjeta 904×580: etiqueta (30 negrita gris, top 830), sello (imagen
  766×239, top 885), razón (38, top 1140, máximo 3 líneas ≈ 120 caracteres), aviso legal (24, top 1322).
- **Final**: tarjeta de compartir resultados a pantalla completa (fondo), que ya muestra el importe ahorrado: no hace
  falta caja de ahorro encima. Caja del CTA (46) abajo, sobre la zona de los badges solo si no tapa el enlace
  `merentapp.com`. Verificar la primera vez en Canva; ajustar posiciones y dejar la captura como alternativa.

Zona segura de TikTok: nada importante por debajo de y=1550 ni pegado a la derecha (x > 960) entre y=900 y 1500.
Límites del conector: no cambia fuentes ni efectos (contorno, sombra), y cada edición devuelve la página
entera (~5k tokens). Para tandas, monta los carruseles de uno en uno.

## Entrega al usuario

- Enlace de Canva.
- Texto del post, hashtags (3–5) y comentario para fijar.
- Checklist:
  1. Arrastra una foto encima de cada página para cambiar el fondo (la idea está en Notas). Fotos hechas con
     el móvil, sin caras reconocibles.
  2. Descarga → PNG → todas las páginas.
  3. Sube en modo foto con un sonido en tendencia.
  4. Activa «Contenido comercial» (promoción de marca propia).
  5. Fija el comentario y responde a los comentarios durante la primera hora.
