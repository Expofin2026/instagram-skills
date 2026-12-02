# 02 · Nicho: qué funciona en fotovoltaico y acumulación en Italia (`ig-viral`)

La skill indica usar YouTube Shorts cuando Instagram no muestra los datos: el mismo tipo de gancho funciona en los dos sitios, y en YouTube las vistas y las transcripciones son públicas.

**Muestra:** 12 canales italianos, los últimos 24 Shorts de cada uno (277 en total).
De ellos analicé los 22 que más superan a su propio canal y los 14 que menos, extrayendo el gancho hablado (lo que se dice antes del segundo 3).
Datos en `dati/nicho-captured.tsv`.

| Tipo | Canales |
|---|---|
| Directos (empresas que venden) | Il Sole in Tasca, IS ENERGY Srl, Meridiana Energia, Tekno Umbra, Soluzioni Green |
| Adyacentes (creadores) | Andrea Piccinelli, Ecopower con Simone, David Ulivelli, Alessandro Autiero |
| Grandes, solo para formato | Matteo Valenza, Corrado Lai (il Prof Elettrico), Bosco di Ogigia (descartado: es de jardinería) |

## Los que más superan a su canal

| Veces su mediana | Canal | Gancho hablado (primeros 3 s) |
|---|---|---|
| 56x | Il Sole in Tasca | "Il conflitto che stiamo vivendo oggi purtroppo è entrato nella testa…" (bollette fuori controllo) |
| 50x | Il Sole in Tasca | "Se vivi in Friuli, quanto tempo ti rimane per ottenere i contributi…" |
| 35x | Il Sole in Tasca | "Guarda bene questi dati. Negli ultimi 10 anni il costo del…" |
| 19x | Meridiana Energia | Título: "Errori di installazione da evitare ASSOLUTAMENTE" (impianto reale) |
| 17x | Il Sole in Tasca | "Per te che magari hai una caldaia a pellet vecchia, vecchia, vecchia…" |
| 9x | Andrea Piccinelli | "Compreresti una macchina da €10.000 per poi…" |
| 7x | Soluzioni Green | "È immobile da ore, non è morto…" (humor de obra) |
| 4,5x | Meridiana Energia | "Quanto si risparmia con un impianto fotovoltaico? Spoiler…" |
| 4,4x | IS ENERGY | "L'energia che non utilizzi alle 13:00, quando sei fuori…" |
| 3,6x | Soluzioni Green | "La pompa di calore serve? No, non serve." |

## Los que menos

| Veces su mediana | Gancho |
|---|---|
| 0,2x | "il fotovoltaico con accumulo conviene" |
| 0,3x | "stai pensando di installare un impianto fotovoltaico" |
| 0,2x | "L'energia è la quantità di potenza utilizzata" |
| 0,2x | "continuiamo questa analisi andando a chiederci" |
| 0,1x | Promociones de Amazon, directos de instalación, lanzamientos de startup |

## Qué está funcionando

1. **Tres formas de gancho que se repiten arriba y no aparecen abajo:**
   - **A. Hablar a una persona concreta:** "Se vivi in Friuli…", "Per te che hai una caldaia vecchia…". Aparece 3 veces arriba y ninguna abajo.
   - **B. Noticia o crisis que sube la factura:** guerra, precio de la energía, "guarda questi dati". 3 veces arriba, todas de Il Sole in Tasca.
   - **C. Pregunta con dinero o comparación absurda:** "Compreresti una macchina da €10.000…", "Quanto si risparmia? Spoiler". 2 veces arriba.
   - Una cuarta forma que no está en `hooks.json`: **"dato horario"**, como "L'energia che non usi alle 13:00". Merece la pena probarla.
2. **Diferencia estructural:** los ganchos de arriba tienen unas 9,5 palabras, frente a 6 en los de abajo. Los de abajo son etiquetas de tema ("il fotovoltaico conviene"); los de arriba son situaciones concretas.
3. **Clasificación automática:** 30 de 31 ganchos quedaron sin clasificar porque el clasificador de `swipe.py` solo reconoce inglés. Los leí a mano, como indica la skill.

**Confianza:** media. Son 36 Shorts de 11 canales útiles, y la mitad de los éxitos son de un mismo canal (Il Sole in Tasca). Es suficiente para elegir los próximos ganchos, no para sacar una ley general.

## Tu versión (ya convertida en reels en [04](04-reels.md))

| Forma | Línea para Expofin |
|---|---|
| A. Persona concreta | "Se abiti in una zona dove la corrente salta d'inverno, guarda questa casa." |
| B. Noticia | "7:30. Corrente staccata in tutta la via." (aviso real de e-distribuzione del 14 de octubre) |
| C. Dinero | "Il prezzo che nessuno dice: 16-18 mila euro." |
| Dato horario | "Alle 13 il tuo fotovoltaico regala energia alla rete. Alle 20 la ricompri." (necesita cifras vuestras) |
