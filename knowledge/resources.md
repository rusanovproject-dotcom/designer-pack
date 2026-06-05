---
owner: Designer
---

# Внешние ресурсы для дизайнера

## Бесплатные фото (референсы, composite)

### Unsplash API
```bash
curl "https://api.unsplash.com/search/photos?query=ЗАПРОС&per_page=5&client_id=$UNSPLASH_KEY"
```
Лицензия: бесплатно, без атрибуции для коммерческого использования.

### Pexels API
```bash
curl "https://api.pexels.com/v1/search?query=ЗАПРОС&per_page=5" -H "Authorization: $PEXELS_KEY"
```
Лицензия: бесплатно, без атрибуции.

> Если API-ключей нет — ищи вручную на unsplash.com / pexels.com. Скачивай в /tmp/. Ключи держи в `.env`, не в коде.

## Текстуры (ImageMagick, бесплатно)

```bash
# Noise/grain overlay
magick -size 1920x1080 xc: +noise Gaussian -channel G -separate /tmp/noise.png

# Gradient mesh (под свою палитру)
magick -size 1920x1080 gradient:'#0c0c10'-'#141418' /tmp/gradient-dark.png

# Radial gradient (виньетка)
magick -size 1920x1080 radial-gradient:'#141418'-'#0c0c10' /tmp/vignette.png
```

## Иконки (для UI-элементов и брифов)

| Набор | URL | Лицензия | Стиль |
|-------|-----|----------|-------|
| Lucide | https://lucide.dev | MIT | Линейный, минимальный (дефолт shadcn) |
| Heroicons | https://heroicons.com | MIT | Outline + Solid |
| Phosphor | https://phosphoricons.com | MIT | 6 весов |
| Tabler Icons | https://tabler.io/icons | MIT | 5000+ SVG |

В кодовом треке дефолт — Lucide React (`lucide-react`).

## Шрифты (Google Fonts — бесплатно)

Подбор — по выбранному стилю (`styles.md` / `overrides.md`). Частые рабочие пары:
- **Inter** — универсальный основной текст
- **Space Grotesk** — акцент, лого, цифры
- **Orbitron / Rajdhani / Chakra Petch** — техно-заголовки
- **Cormorant Garamond / Playfair Display** — классические заголовки
- **Manrope / Outfit / Geist** — современный нейтральный sans

## Референсы и вдохновение

- **Behance / Dribbble** — поиск по теме («dark dashboard ui», «minimal portfolio»)
- **ArtStation** — арт и скульптурные стили
- Скилл `webapp-testing` (Playwright) — скриншот любого сайта-референса
- Если подключён MCP `lazyweb` — поиск дизайн-референсов прямо из инструментов

> Свои наработанные референсы храни в проекте (`knowledge/brand-references/` или папка проекта), не в паке.
