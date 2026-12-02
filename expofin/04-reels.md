# 04 · Tres reels listos para grabar (`ig-reel` + `ig-caption` + `ig-human`)

Están en italiano para decirlos tal cual. Formato 9:16, entre 33 y 37 segundos.
**Antes de grabar, rellenad los `{{huecos}}` con datos reales.** La skill no inventa cifras.

Avisos sobre las herramientas (calibradas para inglés):
- `hookscore.py` da puntuaciones bajas a cualquier gancho en italiano. Por eso puntué también la traducción al inglés, que mide la estructura del gancho.
- En `detect.py` valen la variación de frases, el vocabulario genérico ("slop") y la huella tipográfica, que dan 79–100 en los 3 guiones. La parte "VOICE" busca contracciones inglesas y aquí no aplica.

Reglas de grabación de la skill:
- Sin saludo ni logo al principio: el vídeo empieza por la frase del gancho.
- Cambiad de plano en cada frase.
- Texto en pantalla de 6 palabras como máximo, entre y=230 e y=1440, dejando libres los 230 px de la derecha.
- Subtítulos siempre puestos, porque la mayoría lo ve sin sonido.

---

## Reel 1: Blackout (prueba)

Es el tema que mejor funciona en vuestro canal y está en vuestra cuadrícula. Se apoya en la forma "noticia" del nicho.

**Ganchos puntuados** (traducción al inglés / original en italiano):

| Puntos (EN) | Gancho |
|---|---|
| **59,8** | **"7:30. Corrente staccata in tutta la via."** (versión acortada del gancho con fecha; usa el aviso real del 14 de octubre) |
| 56,0 | "Tutta la via al buio. Tranne una casa." |
| bajo | "Se domani salta la luce, cosa resta acceso a casa tua?" |

```
7:30. Corrente staccata in tutta la via.
Una sola casa è rimasta accesa.
L'avviso di e-distribuzione diceva fino alle 14, e qui dentro per tutta la mattina nessuno si è accorto di niente.
Questa.
Nel locale tecnico: due batterie da 10 kWh.
La rete salta, la casa va in backup. Da sola.
Luci accese. Frigo acceso.
{{elettrodomestico acceso nel video}} acceso.
Senti? Niente ventole. Silenzio.
Batteria semi-solida, anodo in grafene.
Scalda poco. Per questo dura.
Quanti kWh servono a te? Scrivi BLACKOUT.
La prossima volta che staccano la corrente, resti acceso.
```

**Textos en pantalla**

| Tiempo | Texto | Imagen |
|---|---|---|
| 0:00 | **7:30 · CORRENTE STACCATA** | Calle oscura y aviso de e-distribuzione |
| 0:03 | UNA CASA ACCESA | Casa iluminada |
| 0:05 | FINO ALLE 14 | Cerca del aviso. Es la frase larga: cambiad 2 planos dentro de ella |
| 0:12 | 2 × 10 kWh | Sala técnica |
| 0:15 | BACKUP AUTOMATICO | Pantalla del inversor |
| 0:19 | LUCI · FRIGO · {{…}} | Planos rápidos de electrodomésticos encendidos |
| 0:22 | ZERO VENTOLE | Primer plano de la batería, con el sonido ambiente |
| 0:28 | SCRIVI "BLACKOUT" | |

Duración: 33,8 s en 13 frases · el final repite "corrente" para que el vídeo se vuelva a ver en bucle · variación de frases 79, vocabulario genérico 100, huella tipográfica 100.
⚠️ Comprobad el horario exacto en el aviso real y no mostréis lecturas de consumo del inversor que no cuadren: un comentarista ya cuestionó los 3,63 kW del vídeo anterior.

**Caption** (`caption.py`: REVIEW solo porque no reconoce "scrivi … nei commenti" como petición; todo lo demás PASS)
```
Scrivi BLACKOUT nei commenti e ti diciamo quanti kWh servono per tenere accesa casa tua.

Il 14 ottobre e-distribuzione ha staccato la corrente in tutta la via per lavori. In questa casa nessuno se n'è accorto: due batterie da 10 kWh con fotovoltaico, backup automatico.

Batteria per fotovoltaico semi-solida con anodo in grafene, di Expofin. Niente ventole, temperatura bassa, pensata per durare.

Accumulo fotovoltaico, backup per blackout, batteria per casa.

#fotovoltaico #accumuloenergetico #blackout
```

---

## Reel 2: Prezzo (opinión y oferta)

Responde a la objeción número 1 de los comentarios y usa la forma "dinero" del nicho.

| Puntos (EN) | Gancho |
|---|---|
| **61,2** | **"Il prezzo che nessuno dice: 16-18 mila euro."** |
| 56,8 | "Compreresti una batteria che dura la metà solo perché costa meno?" |
| 51,7 | "16-18 mila euro per fotovoltaico e batteria. Ci avete scritto: troppo." |

```
Il prezzo che nessuno dice: 16-18 mila euro.
Chiavi in mano: 6,5 kWp e batteria da 10 kWh.
Pratiche e allaccio compresi.
Ci avete scritto: troppo. Facciamo i conti.
Cella al litio LFP, nel test: 6.550 cicli.
La nostra cella, stesso test: 15.520 cicli.
Stessa capacità residua: 72%.
Più del doppio dei cicli.
Quindi la domanda giusta non è quanto costa all'inizio, ma quanto ti costa ogni volta che la carichi e la scarichi.
{{prezzo batteria}} diviso 15.520: {{euro}} a ciclo.
Vuoi il conto sui tuoi consumi? Scrivi CONTI.
Poi decidi tu se il prezzo è troppo.
```

**Textos en pantalla:** `16-18.000 € CHIAVI IN MANO` · `6,5 kWp + 10 kWh` · `"TROPPO?"` (captura de un comentario real, sin el nombre del autor) · `LFP: 6.550 CICLI` · `NOI: 15.520 CICLI` · `72% IN ENTRAMBI` · `COSTO PER CICLO` · `SCRIVI "CONTI"`

Duración: 36,8 s · variación de frases 91 · caption READY.
⚠️ Fuentes: el precio sale del vídeo de Valenza "Quanto costa"; los ciclos, del documento de test que él cita (pág. 6: celda EFS 314 al 72,23 % tras 15.520 ciclos, frente a celda líquida 314 al 71,85 % tras 6.550). Tened ese documento a mano para enlazarlo si alguien lo pide.

**Caption**
```
Scrivi CONTI nei commenti e facciamo il calcolo sui tuoi consumi reali.

16-18 mila euro chiavi in mano per 6,5 kWp e 10 kWh di accumulo, pratiche e allaccio compresi. Sotto i nostri video ci avete scritto che è troppo, quindi mettiamo i numeri sul tavolo.

Nel test di durata la nostra cella semi-solida ha fatto 15.520 cicli al 72% di capacità. Una cella LFP nello stesso test: 6.550 cicli.

Prezzo fotovoltaico con batteria, costo accumulo, quanto costa una batteria per casa.

#fotovoltaico #batteriafotovoltaico #accumuloenergetico
```

---

## Reel 3: Semi-solida (opinión: reconocer y corregir)

Es el gancho con mejor puntuación de los tres: **80 STRONG** en inglés. Desactiva la crítica más repetida.

| Puntos (EN) | Gancho |
|---|---|
| **80,0** | **"Expofin Solid Power non è allo stato solido. Ve lo diciamo noi."** |
| 51 aprox. | "Solid Power è un'etichetta attira fessi. Ci avete scritto così." |
| 49 aprox. | "Stato solido o semi-solido? La risposta onesta in 30 secondi." |

```
Expofin Solid Power non è allo stato solido.
Ve lo diciamo noi.
È semi-solida.
Elettrolita in parte in gel. Anodo in grafite e grafene.
Risultato: scalda molto meno.
Meno calore vuol dire meno dendriti, quei piccoli cristalli che col tempo si formano dentro le batterie al litio e le consumano.
Test del chiodo: niente fiamme.
Test di durata: 15.520 cicli al 72%.
Il nome Solid Power ha confuso, lo sappiamo.
Da oggi la chiamiamo semi-solida.
Altre domande tecniche? Scrivile qui sotto.
Semi-solida, non solida. Adesso sai perché.
```

**Textos en pantalla:** `NON È ALLO STATO SOLIDO` · `È SEMI-SOLIDA` · `GEL + GRAFENE` · `SCALDA MENO` · `MENO DENDRITI` (animación de cristales; es la frase larga, cambiad de plano a mitad) · `TEST DEL CHIODO: 0 FIAMME` · `15.520 CICLI · 72%` · `SCRIVI LA TUA DOMANDA`

Duración: 32,2 s · variación de frases 100.
⚠️ **Grabad las 2 líneas sobre el nombre solo si la empresa aprueba el cambio** (ver [07](07-mensaje-tecnico-y-web.md)). Si no, quitadlas: el reel queda en unos 27 segundos y sigue funcionando.

**Caption**
```
Scrivi la tua domanda tecnica nei commenti: le migliori diventano il prossimo video.

Expofin Solid Power non è una batteria allo stato solido. È semi-solida: parte dell'elettrolita è in gel e l'anodo è in grafite e grafene. Scalda meno di una batteria al litio tradizionale, e da questo dipendono sicurezza e durata.

Ce lo avete chiesto in tanti, ed era giusto chiarirlo.

Batteria semi-solida, batteria al grafene, accumulo per fotovoltaico.

#batteriasemisolida #grafene #fotovoltaico
```

Los archivos `.txt` de cada guion y caption están en `reels/` por si queréis volver a pasarlos por las herramientas.
