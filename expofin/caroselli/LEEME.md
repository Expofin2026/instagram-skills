# Carruseles (`ig-carousel`)

| Carpeta | Cuándo | Qué es |
|---|---|---|
| `carosello1-kwh/` | Semana 1, viernes | "Quanti kWh ti servono?": calcular la batería con la factura, 8 diapositivas |
| `carosello2-cicli/` | Semana 2, viernes | "15.520 cicli contro 6.550": el test de durata, 8 diapositivas |

Subid los PNG `01.png` … `08.png` en orden. Captions en `caption-c1.txt` y `caption-c2.txt`. Revisadas con `caption.py`: el único aviso es "ONE ASK", porque la herramienta no reconoce "scrivi … nei commenti" en italiano.

**Texto alternativo de la portada:**
- C1: "Quanti kWh ti servono? Il conto della batteria in 3 passaggi con la bolletta."
- C2: "15.520 cicli contro 6.550: confronto di durata tra cella semi-solida e cella LFP."

**Para cambiar un texto:** editad el `.json` y regenerad las imágenes:

```bash
python3 render.py carosello1-kwh.json $PWD/carosello1-kwh
```

```bash
node shot.js $PWD/carosello1-kwh/slides.html $PWD/carosello1-kwh
```

El segundo comando necesita Node con Playwright. Si no lo tenéis, abrid `slides.html` en el navegador y haced capturas de 1080×1350.

**Antes de publicar:**
- C1: la tabla es una estimación orientativa (el 50 % del consumo diario por la tarde y la noche). Pedid al técnico que la valide.
- C2: tened el documento de test a mano para enviarlo a quien escriba TEST, y confirmad que se puede compartir.
- Colores: negro y cian sacados del logo. Si tenéis manual de marca, cambiad las 2 variables de color en `render.py`.
