# Credits & Attribution — Designer pack

Что в паке внешнего, откуда и под какой лицензией.

---

## frontend-slides — MIT

**Что:** скилл генерации HTML-презенаций (zero-dependency, viewport-fitting, anti-AI-slop). Поставляется со своим `LICENSE` (MIT) в `skills/frontend-slides/`.

**Как используется:** без изменений логики, как самостоятельный скилл кодового трека.

---

## MCP-серверы (вызываются, не копируются)

Пак инструктирует дизайнера вызывать внешние MCP-серверы — сами серверы НЕ входят в пак, подключаются автором отдельно:

| Сервер | Назначение |
|--------|-----------|
| Magic UI (`mcp__magic-ui__*`) | анимированные компоненты лендинга |
| ReactBits (`mcp__reactbits__*`) | WebGL-фоны и текст-эффекты |
| Aceternity UI (`mcp__aceternity-ui__*`) | premium-компоненты, 3D, свечения |
| 21st.dev Magic (`mcp__21st-magic__*`) | генерация UI из описания |
| Context7 (`mcp__context7__*`) | актуальная документация библиотек |
| excalidraw (`mcp__excalidraw__*`) | схемы и инфографика (опционально) |

Атрибуция не требуется (серверы вызываются, не копируются), упомянуто для полноты.

---

## Внешние модели генерации (вызываются через API, ключи у автора)

- **Google Vertex AI** — Imagen / Gemini Image (Nano Banana). Обёртка `skills/image-gen/scripts/generate-vertex.py`. Авторизация — `gcloud`, проект — env.
- **OpenAI image** (`gpt-image-2`) — обёртка `skills/image-gen/scripts/generate-gpt.py`. OpenAI-совместимый endpoint, ключ — env.
- **Replicate** — flux-schnell, Real-ESRGAN, background-remover (851-labs), Grounded SAM (schananas), flux-fill-pro, bria expand. Вызываются через API, токен — env.

В скриптах пака **нет хардкод-секретов** — все ключи и проекты читаются из переменных окружения / локального `.env`.

---

## Стек кодового трека (open-source, подключается автором)

Next.js, Tailwind CSS, shadcn/ui, Motion, GSAP, Lenis, Lucide — каждый под своей лицензией (преимущественно MIT). Устанавливаются автором через npm, в пак не входят.

---

## Инструменты обработки

- **ImageMagick** — локальная обработка изображений (ресайз, compose, текстуры, наложение текста). ApacheV2-совместимая лицензия. Устанавливается автором (`brew install imagemagick` и т.п.).

---

**Остальной пакет** (ядро агента, knowledge, скиллы кроме frontend-slides) — авторская сборка, свободное распространение при сохранении атрибуции.
