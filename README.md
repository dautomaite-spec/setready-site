# setready.nl

Voorpagina van Setready. Statische pagina op GitHub Pages, zonder scripts, cookies of externe verzoeken. `noindex` en `robots.txt` staan bewust aan zolang de site niet publiek is.

- `index.html`: de hele pagina, CSS inline.
- `fonts/inter-latin.woff2`: Inter (OFL, zie `fonts/OFL.txt`), lokaal geserveerd.
- `img/schermen/`: screenshots als webp.

## Screenshots vervangen

Nieuwe versies met dezelfde namen in `setready/docs/verkoop/beeld/` zetten en draaien:

    python scripts/beeld.py

Vereist Pillow (`pip install pillow`). Het script verkleint en comprimeert naar webp (maximaal 200 KB per stuk). Verandert de verhouding van een scherm, pas dan `width` en `height` in `index.html` aan.

Lokaal bekijken: `python -m http.server 8765` en open http://127.0.0.1:8765.
