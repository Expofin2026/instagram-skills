#!/usr/bin/env python3
"""Genera expofin/piano-reel.html a partir de los guiones y captions de expofin/reels/.

Uso:  python3 expofin/strumenti/build_piano.py
Vuelve a ejecutarlo después de editar cualquier guion (.txt) para actualizar la página.
"""
import html, json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REELS = os.path.join(ROOT, "reels")
BEATS = os.path.join(ROOT, "..", ".claude", "skills", "ig-reel", "beats.py")
E = html.escape


def beats(name):
    out = subprocess.run(["python3", BEATS, os.path.join(REELS, name + ".txt"),
                          "--wpm", "160", "--target", "35", "--json"],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def read(name):
    return open(os.path.join(REELS, name), encoding="utf-8").read().strip()


REEL_DATA = [
    {
        "id": "r1", "file": "reel3-semisolida", "cap": "caption3.txt",
        "title": "Semi-solida, ve lo diciamo noi", "type": "Opinión",
        "when": "Mar 8 dic · 19:30", "kw": "tu pregunta técnica",
        "hook": "Expofin Solid Power non è allo stato solido.", "score": "80 STRONG",
        "alts": [["Solid Power è un'etichetta attira fessi. Ci avete scritto così.", "≈51"],
                 ["Stato solido o semi-solido? La risposta onesta in 30 secondi.", "≈49"]],
        "why": [
            "Es la crítica más repetida en vuestros comentarios de YouTube (\"SEMI?\", \"attira fessi\", \"LFP con elettrolita gelificato\").",
            "El propio Matteo Valenza dice en el vídeo de FAQ (161.000 vistas) que \"è più corretto dire semi-solido\". Si lo dice él y no vosotros, parece que escondéis algo.",
            "Va primero porque quita el argumento a los críticos antes de hablar de precio. Un gancho que contradice lo esperado (\"non è…\", \"ve lo diciamo noi\") es la forma que mejor puntúa en hookscore: 80 STRONG.",
        ],
        "screen": ["NON È ALLO STATO SOLIDO", "È SEMI-SOLIDA", "GEL + GRAFENE", "SCALDA MENO",
                   "MENO DENDRITI", "TEST DEL CHIODO: 0 FIAMME", "15.520 CICLI · 72%", "SCRIVI LA TUA DOMANDA"],
        "how": [
            "<b>Quién:</b> un técnico de Expofin a cámara, con bata o polo de la empresa. Mejor alguien del equipo que un actor.",
            "<b>Dónde:</b> sala técnica o laboratorio, con un módulo abierto o una celda en la mano.",
            "<b>Planos:</b> primer plano de la etiqueta \"Solid Power\" en el segundo 0; animación simple de cristales en \"dendriti\"; si tenéis vídeo del test del clavo, 2 segundos de él.",
            "<b>Condición:</b> las 2 frases sobre el nombre solo si la dirección aprueba el cambio. Si no, se quitan y el reel queda en unos 27 segundos.",
        ],
        "check": ["Aprobación del mensaje \"semi-solida\" (07-mensaje-tecnico-y-web.md)",
                  "Vídeo o foto real del test del clavo, si existe",
                  "Documento de test EFS 314 disponible para quien lo pida"],
        "kpi": "Comentarios con preguntas técnicas y tono de los comentarios (menos ataques). Objetivo: más de 10 preguntas reales.",
    },
    {
        "id": "r2", "file": "reel1-blackout", "cap": "caption1.txt",
        "title": "Blackout: tutta la via al buio", "type": "Prueba",
        "when": "Jue 10 dic · 19:30", "kw": "BLACKOUT",
        "hook": "7:30. Corrente staccata in tutta la via.", "score": "59,8 OK",
        "alts": [["Tutta la via al buio. Tranne una casa.", "56,0"],
                 ["Se domani salta la luce, cosa resta acceso a casa tua?", "bajo"]],
        "why": [
            "Es vuestro mejor tema orgánico: el Short \"Tutta la via senza corrente…\" hizo 2.765 vistas, 4,6 veces la mediana del canal (600).",
            "Ya existe la portada \"AL BUIO… MA QUESTA CASA NO\" en la cuadrícula: este reel la convierte en una historia con gancho en el segundo 0.",
            "En el nicho, los ganchos de noticia concreta (hora, fecha, aviso real) están entre los que más superan a su canal (Il Sole in Tasca: 35x–56x).",
        ],
        "screen": ["7:30 · CORRENTE STACCATA", "UNA CASA ACCESA", "FINO ALLE 14", "2 × 10 kWh",
                   "BACKUP AUTOMATICO", "LUCI · FRIGO · {{…}}", "ZERO VENTOLE", "SCRIVI \"BLACKOUT\""],
        "how": [
            "<b>Material:</b> reutilizad lo grabado el 14 de octubre (calle a oscuras, aviso de e-distribuzione, casa iluminada). No hace falta volver a grabar todo.",
            "<b>Voz:</b> voz en off sobre las imágenes y a cámara solo en la sala técnica.",
            "<b>Sonido:</b> dejad 1 segundo de silencio real junto a la batería en \"Senti? Niente ventole\".",
            "<b>Cuidado:</b> no mostréis lecturas de potencia del inversor que no cuadren con lo encendido; un comentarista ya lo cuestionó.",
        ],
        "check": ["Horario exacto del aviso de e-distribuzione", "Qué electrodoméstico aparece encendido ({{…}})",
                  "Permiso del propietario de la casa"],
        "kpi": "Compartidos y mensajes privados con BLACKOUT. Objetivo: superar 4,6 veces la mediana, como el Short.",
    },
    {
        "id": "r3", "file": "reel2-prezzo", "cap": "caption2.txt",
        "title": "Il prezzo che nessuno dice", "type": "Oferta",
        "when": "Dom 13 dic · 18:30", "kw": "CONTI",
        "hook": "Il prezzo che nessuno dice: 16-18 mila euro.", "score": "61,2 OK",
        "alts": [["Compreresti una batteria che dura la metà solo perché costa meno?", "56,8"],
                 ["16-18 mila euro per fotovoltaico e batteria. Ci avete scritto: troppo.", "51,7"]],
        "why": [
            "\"Quanto costa installarle?\" es el único vídeo grande con conversación real: 47.954 vistas, 323 \"me gusta\" y 49 comentarios. El precio es lo que la gente quiere saber.",
            "La objeción número 1 en los comentarios es \"16–18 mil es demasiado, un LFP cuesta unos 10 mil\". Responderla de frente con datos da más confianza que esquivarla.",
            "En el nicho, los ganchos de dinero (\"Compreresti una macchina da €10.000…\") superan 9 veces a su canal.",
        ],
        "screen": ["16-18.000 € CHIAVI IN MANO", "6,5 kWp + 10 kWh", "\"TROPPO?\"", "LFP: 6.550 CICLI",
                   "NOI: 15.520 CICLI", "72% IN ENTRAMBI", "COSTO PER CICLO", "SCRIVI \"CONTI\""],
        "how": [
            "<b>Quién:</b> el responsable comercial, a cámara, sentado y tranquilo. Tono de \"os enseño las cuentas\", no de venta.",
            "<b>Plano clave:</b> captura de un comentario crítico real en pantalla, sin el nombre del autor.",
            "<b>Gráfico:</b> dos barras (6.550 frente a 15.520) que crecen en pantalla. Se pueden reutilizar las diapositivas del carrusel 2.",
            "<b>Fijar:</b> este reel va en la segunda posición fijada del perfil.",
        ],
        "check": ["{{prezzo batteria}} y {{euro}} por ciclo con cifras reales", "Que 16–18 mil sigue siendo el precio vigente",
                  "Documento de test listo para quien lo pida"],
        "kpi": "Mensajes privados con CONTI y solicitudes de presupuesto. Es el reel de conversión.",
    },
    {
        "id": "r4", "file": "reel4-sicurezza", "cap": "caption4.txt",
        "title": "3 posti dove non mettere la batteria", "type": "Enseñar",
        "when": "Mar 15 dic · 19:30", "kw": "DOVE",
        "hook": "3 posti dove non mettere mai batteria e inverter.", "score": "85,6 STRONG",
        "alts": [["Hai l'inverter in sottotetto? Spostalo.", "62,2"],
                 ["Una batteria al litio che prende fuoco non si spegne.", "54,6"]],
        "why": [
            "Sale de vuestro propio material: la conferencia \"FER e sicurezza negli impianti fotovoltaici\" (27 min) solo tuvo 379 vistas. El contenido es bueno, pero estaba enterrado.",
            "El técnico antincendios dice: inverter nunca en el sottotetto, ni en un sgabuzzino cerrado, ni en la sala de la caldera; una batería de litio en llamas no se apaga hasta que se consume; hace falta un seccionamiento neto para los bomberos.",
            "Es el gancho con mejor puntuación de los cinco (85,6 STRONG) y tiene forma de lista numerada, que se guarda y se comparte. La seguridad es vuestro argumento diferencial frente al litio.",
        ],
        "screen": ["3 POSTI DA EVITARE", "1 · SOTTOTETTO", "2 · SGABUZZINO", "3 · LOCALE CALDAIA",
                   "IL LITIO NON SI SPEGNE", "SEZIONAMENTO NETTO", "ZERO VENTOLE", "SCRIVI \"DOVE\""],
        "how": [
            "<b>Formato:</b> \"tour\" con 3 paradas reales: un sottotetto, un trastero cerrado y una sala de caldera (vale una casa de cliente o una de muestra). Un dedo señalando y una X roja en cada sitio.",
            "<b>Inserto:</b> 3 segundos del ponente de la conferencia (vídeo gJ3cFBlXQPg) diciendo la frase sobre el litio, con su permiso.",
            "<b>Cierre:</b> la batería Expofin instalada en un sitio correcto, ventilado y accesible.",
        ],
        "check": ["Permiso del ponente para usar su fragmento", "Que la instalación del cierre cumple la circular de los Vigili del Fuoco",
                  "Revisión de un técnico antes de publicar"],
        "kpi": "Guardados y compartidos (es contenido útil). Comentarios DOVE: cada uno es un posible cliente con instalación existente.",
    },
    {
        "id": "r5", "file": "reel5-contotermico", "cap": "caption5.txt",
        "title": "Conto Termico 3.0: il 65%", "type": "Enseñar / B2B",
        "when": "Jue 17 dic · 8:00", "kw": "65",
        "hook": "Il 65% del Conto Termico non è uno sconto.", "score": "78,7 STRONG",
        "alts": [["Conto Termico 3.0: fino al 65%. Ma un errore te lo fa restituire doppio.", "70,9"],
                 ["Se hai già preso una detrazione, il Conto Termico 3.0 può non spettarti.", "70,9"]],
        "why": [
            "Recicla la conferencia \"Fotovoltaico e Conto Termico 3.0\" (57 min, 572 vistas). La web ya promete \"fino al 65% di contributi a fondo perduto\" y aquí lo convertimos en 35 segundos.",
            "Abre la segunda línea de negocio (empresas, condominios, PA), que hoy no tiene contenido corto.",
            "Forma \"dinero + aviso\": en el nicho, los vídeos de ayudas con fecha o requisito (\"quanto tempo ti rimane per i contributi\") superan 50 veces a su canal.",
        ],
        "screen": ["65% ≠ SCONTO", "CONTRIBUTO SUL CONTO", "3 ERRORI", "1 · DETRAZIONE GIÀ PRESA",
                   "2 · DITTA SENZA REQUISITI", "3 · DOCUMENTI INCOMPLETI", "RESTITUISCI IL DOPPIO", "SCRIVI \"65\""],
        "how": [
            "<b>Quién:</b> el consultor de incentivos de Expofin, a cámara, en la oficina.",
            "<b>Hora:</b> 8:00 de la mañana, porque el público son empresas y administradores. Es la excepción a las 19:30.",
            "<b>Plano:</b> mano marcando con un rotulador los 3 errores en una pizarra o en una hoja.",
            "<b>También para LinkedIn:</b> súbelo igual en la página de empresa de Expofin.",
        ],
        "check": ["Que un experto en incentivos confirme las 3 causas y la sanción del doble con la norma vigente del Conto Termico 3.0",
                  "Si queréis citar al ponente de Rimini, su nombre y permiso"],
        "kpi": "Comentarios 65 y mensajes de empresas o administradores. Medir en Instagram y en LinkedIn por separado.",
    },
]

CAL = [
    ("Lun 7", "Perfil", "Aplicar nombre, bio, enlace e historias destacadas. Responder comentarios pendientes.", "setup"),
    ("Mar 8", "Reel 1", "Semi-solida, ve lo diciamo noi · 19:30", "reel"),
    ("Mie 9", "Historias", "Encuesta: ¿has tenido un apagón en casa?", "story"),
    ("Jue 10", "Reel 2", "Blackout · 19:30", "reel"),
    ("Vie 11", "Carrusel 1", "Quanti kWh ti servono? · 19:00", "carousel"),
    ("Dom 13", "Reel 3", "Il prezzo che nessuno dice · 18:30 · fijar", "reel"),
    ("Mar 15", "Reel 4", "3 posti dove non mettere la batteria · 19:30", "reel"),
    ("Jue 17", "Reel 5", "Conto Termico 3.0 · 8:00 · también en LinkedIn", "reel"),
    ("Vie 18", "Carrusel 2", "15.520 cicli contro 6.550 · 19:00", "carousel"),
    ("Dom 20", "Revisión", "Capturas de estadísticas → nueva auditoría con ig-audit", "setup"),
]

IDEAS = [
    ("Rispondo ai commenti", "Reel semanal", "Leer en pantalla un comentario crítico real y contestarlo en 30 s.",
     "\"Ci avete scritto: «…». Ecco la risposta.\"", "Los comentarios ya son vuestra mayor fuente de preguntas. Convierte a los críticos en contenido."),
    ("Termocamera", "Reel", "Cámara térmica sobre la batería en plena descarga y sobre una LFP con ventiladores.",
     "\"35 gradi nella stanza. Guarda la batteria.\"", "En el vídeo del apagón ya se ve la batería \"azul y fría\". Es la prueba visual de \"scalda poco\"."),
    ("Domani ti staccano la luce?", "Reel / carrusel", "Cómo consultar en la web de e-distribuzione las interrupciones programadas en tu calle.",
     "\"Ti dico come sapere se domani resti senza corrente.\"", "Útil para cualquiera, aunque no compre: es lo que más se guarda y se comparte. Abre el tema del apagón."),
    ("Alle 13 regali energia", "Reel", "Gráfico de la app Expofin de un cliente real: excedente a mediodía y consumo por la noche.",
     "\"Alle 13 il tuo fotovoltaico regala energia. Alle 20 la ricompri.\"", "Forma \"dato horario\" del nicho (IS ENERGY, 4,4x). Necesita datos reales de la app."),
    ("Quanto dura col blackout?", "Carrusel", "Horas de autonomía con 10 kWh: frigo, luces, router, caldera.",
     "\"10 kWh: quante ore resisti senza rete?\"", "Responde a la duda que deja el reel del apagón. Las cifras de consumo, del técnico."),
    ("Il cliente racconta", "Reel", "Un cliente real explica por qué eligió la batería (ya hay uno en el vídeo \"Quanto costa\").",
     "\"Ho scelto questa batteria per un motivo solo.\"", "Prueba social auténtica, frente a los comentarios elogiosos que parecen internos."),
    ("Condominio", "Reel", "Qué puede hacer quien vive en un piso: instalación comunitaria o individual, con Federcondominio.",
     "\"Abiti in condominio? Puoi farlo anche tu.\"", "Pregunta real sin responder en YouTube y partnership ya anunciada."),
    ("Auto elettrica in garage", "Reel", "Recorte de la conferencia \"Auto elettriche nelle autorimesse condominiali\".",
     "\"Ricarichi l'auto in garage condominiale? 3 regole.\"", "Material propio con 479 vistas como vídeo largo. Mismo público: dueños de casa electrificada."),
    ("Silenzio", "Reel corto", "10 segundos con un sonómetro junto a la batería frente a un aparato con ventiladores.",
     "\"Ascolta.\"", "Reel muy corto: se vuelve a ver en bucle. El argumento \"sin ventiladores\" se demuestra mejor que contarlo."),
    ("L'installatore", "Reel", "Un instalador certificado cuenta qué le preguntan los clientes y qué responde.",
     "\"Faccio impianti da {{N}} anni. Questa è la domanda che mi fanno tutti.\"", "Atrae a otros instaladores (segunda línea de venta) y da voz técnica independiente."),
    ("Mito o verità", "Historias, quiz semanal", "Sticker de quiz: \"Le batterie al litio si possono spegnere con l'acqua?\"",
     "—", "El quiz enseña dejando que la gente se equivoque. Material del convegno antincendio."),
    ("Valenza in 30 secondi", "Reels", "Recortes de 30 s de los vídeos de Matteo Valenza, con su permiso y citándole.",
     "La frase más fuerte de cada vídeo", "Son vuestros vídeos con más alcance. Recortados ganan una segunda vida en Instagram."),
]

CSS = r"""
:root{
  /* Layout: columna de lectura con índice lateral fijo en escritorio; una sola columna en móvil. */
  --bg:#f5f7f8; --surface:#ffffff; --ink:#0e1a22; --muted:#5a6b77; --line:#dde4e8;
  --accent:#0b8fc7; --accent-ink:#ffffff; --accent-soft:#e3f3fb; --warn:#a15c00; --warn-soft:#fff3df;
  --display:'Archivo',Inter,system-ui,sans-serif; --body:Inter,system-ui,sans-serif; --mono:'JetBrains Mono',ui-monospace,monospace;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --bg:#0a1116; --surface:#111c23; --ink:#e8f0f4; --muted:#93a6b3; --line:#22323c;
  --accent:#3cbdf0; --accent-ink:#04121a; --accent-soft:#0f2c3a; --warn:#f0b04c; --warn-soft:#2c2213; color-scheme:dark}}
:root[data-theme="dark"]{
  --bg:#0a1116; --surface:#111c23; --ink:#e8f0f4; --muted:#93a6b3; --line:#22323c;
  --accent:#3cbdf0; --accent-ink:#04121a; --accent-soft:#0f2c3a; --warn:#f0b04c; --warn-soft:#2c2213; color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font-family:var(--body);font-size:16px;line-height:1.55;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1120px;margin:0 auto;padding-block:40px 80px;display:grid;grid-template-columns:220px minmax(0,1fr);gap:48px}
nav.toc{position:sticky;top:calc(env(safe-area-inset-top,0px) + 24px);align-self:start;font-size:14px}
nav.toc a{display:block;color:var(--muted);text-decoration:none;padding:6px 0;border-left:2px solid var(--line);padding-left:12px}
nav.toc a:hover,nav.toc a:focus-visible{color:var(--ink);border-color:var(--accent)}
nav.toc .grp{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:18px 0 6px}
main{min-width:0}
h1,h2,h3{font-family:var(--display);text-wrap:balance;margin:0}
h1{font-size:clamp(34px,5vw,54px);line-height:1.02;letter-spacing:-.02em;font-weight:800}
h2{font-size:30px;letter-spacing:-.01em;font-weight:800;margin-bottom:14px}
h3{font-size:19px;font-weight:700}
.eyebrow{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);font-weight:700}
.lede{font-size:19px;color:var(--muted);max-width:62ch;margin-top:14px}
section{padding-top:56px;scroll-margin-top:24px}
p{max-width:68ch}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:22px}
.stat{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:16px}
.stat b{display:block;font-family:var(--display);font-size:30px;font-variant-numeric:tabular-nums}
.stat span{font-size:14px;color:var(--muted)}
.find{display:grid;gap:14px;margin-top:18px}
.find div{border-top:1px solid var(--line);padding-top:14px}
.reel{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:26px;margin-top:22px}
.reel-head{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:baseline;justify-content:space-between}
.reel-head h2{margin:0;font-size:28px}
.pill{display:inline-block;font-size:12px;font-weight:700;padding:3px 10px;border-radius:99px;background:var(--accent-soft);color:var(--accent);margin-right:6px}
.meta{font-size:14px;color:var(--muted)}
.hook{margin-top:18px;padding:18px;border-radius:10px;background:var(--accent);color:var(--accent-ink)}
.hook .q{font-family:var(--display);font-size:clamp(20px,3vw,26px);font-weight:800;line-height:1.2}
.hook .s{font-size:13px;margin-top:6px;opacity:.9}
.alts{font-size:14px;color:var(--muted);margin-top:8px}
.grid2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;margin-top:22px}
.grid2>div{min-width:0}
ul.why{padding-left:18px;margin:8px 0 0}ul.why li{margin-bottom:8px}
.script{font-family:var(--body);margin-top:10px;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.beat{display:grid;grid-template-columns:62px minmax(0,1fr);gap:10px;padding:8px 12px;border-top:1px solid var(--line)}
.beat:first-child{border-top:0}
.beat .t{font-family:var(--mono);font-size:12px;color:var(--muted);padding-top:3px;font-variant-numeric:tabular-nums}
.beat.hk{background:var(--accent-soft)}
.cards{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.cards span{font-family:var(--display);font-weight:800;font-size:13px;border:1.5px solid var(--ink);border-radius:6px;padding:4px 8px;letter-spacing:.02em}
pre.cap{white-space:pre-wrap;font-family:var(--body);font-size:14px;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:14px;margin:10px 0 0}
.check{background:var(--warn-soft);color:var(--ink);border-radius:10px;padding:12px 14px;margin-top:18px;font-size:14px}
.check b{color:var(--warn)}
.kpi{margin-top:12px;font-size:14px}
button.copy{font:600 13px var(--body);border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:8px;padding:6px 10px;cursor:pointer}
button.copy:focus-visible,nav.toc a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.row{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:18px}
.cal{display:grid;gap:0;margin-top:14px;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--surface)}
.cal div{display:grid;grid-template-columns:72px 110px minmax(0,1fr);gap:12px;padding:11px 14px;border-top:1px solid var(--line);font-size:15px}
.cal div:first-child{border-top:0}
.cal .d{font-family:var(--mono);font-size:13px;color:var(--muted)}
.cal .k{font-weight:700}
.cal .reel .k{color:var(--accent)}
.ideas{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin-top:14px}
.idea{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px;display:flex;flex-direction:column;gap:6px}
.idea .f{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
.idea q{font-style:italic;display:block}
.idea .w{font-size:14px;color:var(--muted)}
.covers{display:flex;gap:14px;flex-wrap:wrap;margin-top:14px}
.covers figure{margin:0;width:220px;max-width:100%}
.covers img{width:100%;border-radius:8px;border:1px solid var(--line)}
.covers figcaption{font-size:13px;color:var(--muted);margin-top:6px}
ol.steps li{margin-bottom:8px}
table.src{border-collapse:collapse;font-size:14px;width:100%}
table.src td,table.src th{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}
.tbl{overflow-x:auto}
@media (max-width:860px){.wrap{grid-template-columns:minmax(0,1fr)}nav.toc{position:static;display:none}.grid2{grid-template-columns:minmax(0,1fr)}}
@media (max-width:520px){.cal div{grid-template-columns:58px minmax(0,1fr)}.cal .v{grid-column:2}.reel{padding:18px}}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
"""

JS = r"""
document.querySelectorAll('button.copy').forEach(function(b){
  b.addEventListener('click',function(){
    var el=document.getElementById(b.dataset.target); var txt=el.innerText;
    var done=function(){b.textContent='Copiado';setTimeout(function(){b.textContent=b.dataset.label},1600)};
    try{navigator.clipboard.writeText(txt).then(done,function(){sel(el);b.textContent='Seleccionado: copia con Ctrl+C'})}
    catch(e){sel(el);b.textContent='Seleccionado: copia con Ctrl+C'}
  });
});
function sel(el){var r=document.createRange();r.selectNodeContents(el);var s=window.getSelection();s.removeAllRanges();s.addRange(r)}
"""


def fmt(t):
    m, s = divmod(t, 60)
    return f"{int(m)}:{s:04.1f}"


def reel_html(i, r):
    b = beats(r["file"])
    cap = read(r["cap"])
    rows = "".join(
        f"<div class='beat{' hk' if x['label']=='HOOK' else ''}'><span class='t'>{fmt(x['start'])}</span><span>{E(x['text'])}</span></div>"
        for x in b["beats"])
    plain = "\n".join(x["text"] for x in b["beats"])
    alts = " · ".join(f"“{E(a)}” ({E(s)})" for a, s in r["alts"])
    return f"""
<article class="reel" id="{r['id']}">
  <div class="reel-head">
    <div><div class="eyebrow">Reel {i} · {E(r['type'])}</div><h2>{E(r['title'])}</h2></div>
    <div class="meta">{E(r['when'])} · {b['total_seconds']:.0f} s · {len(b['beats'])} frases</div>
  </div>
  <div class="hook"><div class="q">“{E(r['hook'])}”</div>
    <div class="s">Gancho elegido · hookscore {E(r['score'])} (medido en su traducción al inglés)</div></div>
  <div class="alts">Descartados: {alts}</div>
  <div class="grid2">
    <div><h3>Por qué lo publicamos</h3><ul class="why">{''.join(f'<li>{w}</li>' for w in [E(x) for x in r['why']])}</ul>
      <h3 style="margin-top:18px">Cómo lo grabamos</h3><ul class="why">{''.join(f'<li>{h}</li>' for h in r['how'])}</ul></div>
    <div><div class="row" style="margin-top:0"><h3>Guion (italiano)</h3>
      <button class="copy" data-target="s-{r['id']}" data-label="Copiar guion">Copiar guion</button></div>
      <div class="script">{rows}</div><pre id="s-{r['id']}" hidden>{E(plain)}</pre>
      <h3 style="margin-top:18px">Texto en pantalla</h3>
      <div class="cards">{''.join(f'<span>{E(c)}</span>' for c in r['screen'])}</div></div>
  </div>
  <div class="row"><h3>Caption</h3><button class="copy" data-target="c-{r['id']}" data-label="Copiar caption">Copiar caption</button></div>
  <pre class="cap" id="c-{r['id']}">{E(cap)}</pre>
  <div class="kpi"><b>Palabra clave:</b> {E(r['kw'])} · <b>Qué medimos:</b> {E(r['kpi'])}</div>
  <div class="check"><b>Antes de publicar:</b> {' · '.join(E(c) for c in r['check'])}</div>
</article>"""


def page():
    reels = "".join(reel_html(i + 1, r) for i, r in enumerate(REEL_DATA))
    toc_reels = "".join(f"<a href='#{r['id']}'>{i+1}. {E(r['title'])}</a>" for i, r in enumerate(REEL_DATA))
    cal = "".join(f"<div class='{k}'><span class='d'>{E(d)}</span><span class='k'>{E(w)}</span><span class='v'>{E(t)}</span></div>" for d, w, t, k in CAL)
    ideas = "".join(f"<div class='idea'><span class='f'>{E(f)}</span><h3>{E(t)}</h3><span>{E(d)}</span><q>{E(h)}</q><span class='w'>{E(w)}</span></div>" for t, f, d, h, w in IDEAS)
    return f"""<title>Piano Reel Expofin</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap">
<style>{CSS}</style>
<div class="wrap">
<nav class="toc" aria-label="Índice">
  <div class="grp">Plan</div><a href="#porque">Por qué</a><a href="#calendario">Calendario</a>
  <div class="grp">5 reels</div>{toc_reels}
  <div class="grp">Más</div><a href="#carruseles">Carruseles</a><a href="#ideas">Banco de ideas</a><a href="#antes">Antes de empezar</a><a href="#medir">Cómo medimos</a>
</nav>
<main>
<header>
  <div class="eyebrow">Expofin E.S.Co. · Instagram @expofin_enjoyfuture · diciembre 2026</div>
  <h1>5 reels para empezar, y por qué estos</h1>
  <p class="lede">Qué vamos a publicar, cómo lo grabamos y qué datos lo justifican. Los guiones y captions están en italiano, listos para copiar; las explicaciones, en español.</p>
</header>

<section id="porque">
  <div class="eyebrow">El análisis</div><h2>Qué nos dicen los datos</h2>
  <div class="stats">
    <div class="stat"><b>600</b><span>vistas medianas por vídeo en YouTube en 2026 (24 vídeos)</span></div>
    <div class="stat"><b>0,04–0,3</b><span>"me gusta" por 1.000 vistas en los vídeos de más de 100.000: vistas de anuncios, no de comunidad</span></div>
    <div class="stat"><b>4,6x</b><span>el Short del apagón, el mejor resultado orgánico del canal</span></div>
    <div class="stat"><b>38/100</b><span>puntuación del perfil de Instagram según la plantilla de ig-profile</span></div>
  </div>
  <div class="find">
    <div><h3>1. El público quiere dos cosas: el precio y no quedarse a oscuras.</h3><p>El vídeo “Quanto costa installarle?” es el único grande con conversación real (323 “me gusta”, 49 comentarios). El tema apagón es el mejor orgánico.</p></div>
    <div><h3>2. Ninguno de vuestros vídeos tiene gancho en los 3 primeros segundos.</h3><p>Empiezan con música, “Buongiorno a tutti” o “Noi di Expofin siamo una ESCo atipica”. Los 5 reels nuevos empiezan con la frase que decide si alguien se queda.</p></div>
    <div><h3>3. En el nicho ganan los ganchos con situación concreta, dinero o fecha.</h3><p>Analizamos 36 Shorts de 12 canales italianos de fotovoltaico. Los que más superan a su canal hablan a una persona concreta (“Se vivi in Friuli…”) o ponen dinero en la frase (“Compreresti una macchina da €10.000…”). Pierden los que solo nombran el tema.</p></div>
    <div><h3>4. Hay un problema de credibilidad que hay que resolver primero.</h3><p>“Stato solido” frente a “semi-solido”, cinco cifras de ciclos distintas y comentarios elogiosos que el público reconoce como internos. Por eso el primer reel lo aborda de frente.</p></div>
  </div>
</section>

<section id="calendario">
  <div class="eyebrow">Dos semanas</div><h2>Calendario</h2>
  <p>Reels a las 19:30 (público particular, después del trabajo), salvo el del Conto Termico, a las 8:00 para empresas. Historias todos los días (ver 08-historias-semana1.md). Cada reel se sube también como Short a YouTube el mismo día.</p>
  <div class="cal">{cal}</div>
</section>

<section id="reels">
  <div class="eyebrow">Lo que vamos a publicar</div><h2>Los 5 reels</h2>
  <p>Todos duran entre 33 y 37 segundos y siguen la estructura de la skill ig-reel: gancho en 0–2 s, por qué importa, una idea por frase, una sola petición al final y una última frase que repite el gancho para que el vídeo se vuelva a ver. Revisados con beats.py, hookscore.py, detect.py y caption.py.</p>
  {reels}
</section>

<section id="carruseles">
  <div class="eyebrow">Complemento</div><h2>Carruseles ya diseñados</h2>
  <p>8 diapositivas cada uno, en PNG 1080×1350, en la carpeta expofin/caroselli/ del repositorio.</p>
  <div class="covers">
    <figure><img src="c1.png" alt="Portada: Quanti kWh ti servono?"><figcaption>Vie 11 · calcular la batería con la factura</figcaption></figure>
    <figure><img src="c2.png" alt="Portada: 15.520 cicli contro 6.550"><figcaption>Vie 18 · el test de durabilidad</figcaption></figure>
  </div>
</section>

<section id="ideas">
  <div class="eyebrow">Para las semanas siguientes</div><h2>Banco de ideas</h2>
  <p>Sacadas de los comentarios, del material que ya tenéis grabado y de lo que funciona en el nicho. Cada una con su gancho y el porqué.</p>
  <div class="ideas">{ideas}</div>
</section>

<section id="antes">
  <div class="eyebrow">Checklist</div><h2>Antes de empezar</h2>
  <ol class="steps">
    <li><b>Perfil:</b> nombre “Expofin Batterie Fotovoltaico”, bio nueva, un solo enlace (WhatsApp o formulario corto), historias destacadas Blackout · Prezzi · Installazioni · FAQ · Chi siamo.</li>
    <li><b>Mensaje técnico:</b> decidir “semi-solida con anodo in grafene” y una sola cifra de ciclos (15.520 al 72 % en el test EFS 314). Corregirlo en la web.</li>
    <li><b>Comentarios:</b> responder a los 5 clientes pendientes y dejar de comentar desde cuentas del equipo sin identificarse.</li>
    <li><b>Huecos:</b> rellenar los <code>{{{{…}}}}</code> de los guiones con datos reales. Las skills no inventan cifras.</li>
    <li><b>Respuestas preparadas:</b> un mensaje privado listo para cada palabra clave (BLACKOUT, CONTI, DOVE, 65, KWH, TEST).</li>
  </ol>
</section>

<section id="medir">
  <div class="eyebrow">Después</div><h2>Cómo medimos</h2>
  <p>A los 7 días de cada reel, una captura de sus estadísticas. Con eso repetimos ig-audit sobre Instagram y decidimos qué ideas del banco van primero.</p>
  <div class="tbl"><table class="src">
    <tr><th>Métrica</th><th>Por qué importa</th></tr>
    <tr><td>Retención a los 3 s</td><td>Dice si el gancho funcionó. Es la nota del gancho.</td></tr>
    <tr><td>% de alcance a no seguidores</td><td>Dice si el reel salió de vuestra audiencia.</td></tr>
    <tr><td>Compartidos por alcance</td><td>La señal más fuerte: alguien lo manda a otra persona.</td></tr>
    <tr><td>Seguidores por alcance</td><td>Si es bajo con mucho alcance, el problema es el perfil, no el reel.</td></tr>
    <tr><td>Comentarios con la palabra clave</td><td>Contactos reales: cada uno es una conversación de venta.</td></tr>
  </table></div>
</section>
</main>
</div>
<script>{JS}</script>
"""


if __name__ == "__main__":
    out = os.path.join(ROOT, "piano-reel.html")
    open(out, "w", encoding="utf-8").write(page())
    print(out)
