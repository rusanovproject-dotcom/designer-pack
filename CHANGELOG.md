# Designer Pack — Changelog

Все значимые изменения пакета дизайнера. Формат — semver (MAJOR.MINOR.PATCH).

---

## 3.0.0 — 2026-06-04

**Полная пересборка под новую архитектуру. Один дизайн-инженер (растр + код) вместо двух раздельных агентов.**

### Что нового против 2.x
- **Слияние** растрового дизайнера и фронтенд-дизайнера в одного супер-агента. Растр (генерация → обработка → нарезка → QA) и код (лендинги → сайты → презентации) — под одной головой. Модель — opus.
- **MCP-стек как ядро кодового трека** — `mcp-guide.md` стал главной ценностью: Magic UI / ReactBits / Aceternity / 21st.dev / Context7 с порядком выбора и нативным fallback на случай, когда MCP не подключены.
- **Движки генерации настраиваются под автора** — обёртки под Google Vertex (Nano Banana / Imagen), OpenAI image (gpt-image-2), Replicate. Дефолт задаётся в `overrides.md`. Ключи строго в env, в скриптах секретов нет.
- **Стили вынесены в примеры** — вместо захардкоженного личного бренда `styles.md` содержит 4 нейтральных стиля-образца; свой бренд-код автор задаёт в `overrides.md` и он перекрывает примеры.

### Скиллы (9)
- `image-gen` — генерация (Vertex / OpenAI / Replicate обёртки + A/B prompt-lab)
- `image-process` — remove bg, Grounded SAM, inpaint/outpaint, upscale, compose
- `multi-format` — нарезка одного визуала под все платформы
- `visual-qa` — контроль качества (размер/вес/ratio + стиль)
- `creative-brief` — визуальный бриф + промт
- `stylized-imagery` — фирменное арт-направление: шаблон с архетипами + проработанный пример «скульптура + неон» (бывший greek-neotech, обезличен)
- `landing-builder` — сборка лендинга секция за секцией
- `landing-page-generator` — TSX-лендинг (PAS/AIDA/BAB + SEO + Core Web Vitals)
- `frontend-slides` — HTML-презентации, PPT→web, экспорт PDF (MIT)

### Knowledge (9 файлов)
- `INDEX.md` — карта файлов + логика чтения
- `mcp-guide.md` — какой MCP под что, порядок выбора, нативный fallback
- `styles.md` — 4 примера стилей + роутинг (перекрываются overrides)
- `component-decision-matrix.md` — матрица «нужен X → бери Y»
- `landing-playbook.md` — 12 секций лендинга, responsive, performance
- `composition-rules.md` — композиция, текст на визуале, ImageMagick, safe zones
- `formats.md` — размеры под платформы + ТЗ-шаблон
- `prompts.md` / `prompt-templates.md` — промт-шаблоны генерации и UI
- `resources.md` — фото, текстуры, иконки, шрифты

### Шаблоны
- `memory.md` / `failures.md` — append-only, дизайнер ведёт сам
- `overrides.md.template` — стиль, движок генерации, платформы, стек, MCP, границы

### Обезличивание (публичный релиз)
- Вычищены личные имена, личные проекты, личный бренд, абсолютные пути, VPS/инфра-привязки. Все секреты — через env. См. `CREDITS.md`.

---

## Roadmap

- `3.1.0` — скилл `vercel-deploy` (публикация лендинга на живой URL одной командой)
- `3.2.0` — `design-critique` (самопроверка на AI-slop, Design Score A-F)
- `3.3.0` — `brand-onboarding` (интерактивная сборка фирменного стиля → overrides.md)
- `3.4.0` — `site-extract` (извлечение дизайн-токенов с сайта-референса)
