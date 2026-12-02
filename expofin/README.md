# EXPOFIN E.S.Co.: análisis y kit de contenido (diciembre 2026)

Hecho con las skills de `.claude/skills/` sobre datos públicos de YouTube, expofin.eu
y la captura del perfil de Instagram. Los textos para publicar están en italiano;
las explicaciones, en español.

| Archivo | Skill | Qué contiene |
|---|---|---|
| [01-auditoria-youtube.md](01-auditoria-youtube.md) | `ig-audit` | Los 24 vídeos de 2026 ordenados por cuánto superan la mediana del canal |
| [02-nicho.md](02-nicho.md) | `ig-viral` | 12 canales italianos de fotovoltaico, 36 Shorts y los ganchos que funcionan |
| [03-perfil-instagram.md](03-perfil-instagram.md) | `ig-profile` | Puntuación 38/100 y textos nuevos listos para pegar |
| [04-reels.md](04-reels.md) | `ig-reel` + `ig-caption` + `ig-human` | 3 reels: guion, textos en pantalla y caption |
| [05-respuestas-comentarios.md](05-respuestas-comentarios.md) | `ig-reply` | Respuestas a los comentarios reales sin contestar |
| [06-plan-2-semanas.md](06-plan-2-semanas.md) | `ig-plan` | Qué publicar cada día durante 2 semanas |
| [07-mensaje-tecnico-y-web.md](07-mensaje-tecnico-y-web.md) | — | Cifras contradictorias que hay que unificar y arreglos de la web |
| [08-historias-semana1.md](08-historias-semana1.md) | `ig-story` | Historias de cada día de la semana 1, con stickers y qué hacer con las respuestas |
| [caroselli/](caroselli/) | `ig-carousel` | 2 carruseles en PNG 1080×1350 listos para subir, con su caption |
| [piano-reel.html](piano-reel.html) | todas | **El documento para presentar:** los 5 reels con por qué, cómo, guion, caption, calendario y banco de ideas (se regenera con `strumenti/build_piano.py`) |
| [voice.md](voice.md) | — | Borrador de la "voz" de Expofin para que las skills escriban como vosotros |
| `dati/` | — | Los datos crudos (TSV) que usé |

## Lo más importante en 5 líneas

1. **Las vistas grandes de YouTube son de anuncios.** El canal tiene una mediana de 600 vistas. Los vídeos de más de 100.000 tienen entre 0,04 y 0,3 "me gusta" por cada 1.000 vistas, cuando lo orgánico está en 8–25.
2. **Lo que el público pide es el precio y el apagón.** El vídeo "Quanto costa" es el único grande con conversación real, y el Short del apagón es el mejor orgánico (4,6 veces la mediana).
3. **En el nicho ganan los ganchos que hablan de "tú" con una situación concreta, dinero o fecha.** Pierden los ganchos que solo nombran el tema ("il fotovoltaico con accumulo conviene") y las lecciones con definiciones.
4. **Hay un problema de credibilidad que frena todo:** "stato solido" frente a "semi-solido", cinco cifras de ciclos distintas y comentarios elogiosos que el público identifica como internos.
5. **El perfil de Instagram saca 38/100.** El nombre, la bio y el enlace no dicen qué vendéis ni llevan a pedir presupuesto.

## Qué hacer, en orden

1. **Hoy:** cambiar nombre, bio, enlace e historias destacadas de Instagram ([03](03-perfil-instagram.md)). Son 10 minutos.
2. **Esta semana:** decidir el mensaje técnico único y corregirlo en la web ([07](07-mensaje-tecnico-y-web.md)). Dejar de publicar comentarios desde cuentas del equipo.
3. **Esta semana:** responder los comentarios pendientes ([05](05-respuestas-comentarios.md)).
4. **Grabar los 3 reels** ([04](04-reels.md)), rellenando antes los `{{huecos}}` con datos reales.
5. **Seguir el plan** ([06](06-plan-2-semanas.md)) y, a las 2 semanas, mandar capturas de las estadísticas de Instagram para repetir `ig-audit` con datos de Instagram.

## Límites de este análisis

- **Instagram:** solo vi la captura del perfil, no las estadísticas de los reels. La auditoría de reels de Instagram queda pendiente de esos datos.
- **Las herramientas de las skills están calibradas para inglés.** `hookscore.py`, el clasificador de `swipe.py` y la parte "VOICE" de `detect.py` buscan palabras inglesas. Por eso puntué los ganchos también traducidos y leí a mano los ganchos del nicho, como pide la propia skill para los no clasificados.
- **Muestra del nicho:** 36 Shorts de 12 canales. Sirve para ver una tendencia, pero no es una prueba definitiva.
