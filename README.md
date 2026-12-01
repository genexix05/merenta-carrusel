# merenta-carrusel

Plugin de Claude Code con la skill `/carrusel`: crea carruseles de TikTok («En qué gasto mi sueldo siendo X en Y»)
con guion, cuentas comprobadas, comentarios pensados para generar discusión y un diseño de Canva rellenado a partir
de tu plantilla maestra.

## Instalación

```
/plugin marketplace add genexix05/merenta-carrusel
/plugin install carrusel@merenta-carrusel
```

## Requisitos

- Conector de Canva conectado en Claude Code.
- Una plantilla maestra en Canva con 7 páginas (ver la sección «Configuración» de la skill).
- Python 3 para `mapa.py`.

## Uso

```
/carrusel enfermera en Sevilla 1600 € picante
```

La skill propone el guion en el chat, espera tu OK y después monta el diseño en Canva. Los guiones se guardan en
`marketing/tiktok/` de tu proyecto.

## Límites

- Hecho para Merenta (app de finanzas personales). Cambia la marca y el CTA si lo usas para otra app.
- Las personas de los ejemplos son inventadas. No publiques nada que pueda identificar a alguien real.
- Activa «Contenido comercial» al publicar en TikTok si promocionas tu propia app.

## Licencia

MIT.
