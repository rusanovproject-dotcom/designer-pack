---
owner: Designer
purpose: Главная ценность пака. Какой MCP-сервер под что и в каком порядке. Читать перед любым кодовым/веб-визуалом.
---

# MCP-серверы: когда и как использовать

Это **арсенал дизайн-инженера для кодового трека**. Вместо рукописной вёрстки — 400+ готовых React-компонентов через прямой вызов MCP. Если серверы не подключены — внизу есть нативный fallback.

## Порядок выбора компонентов (закон)

**ВСЕГДА:** Magic UI → ReactBits → Aceternity UI → пиши сам

Идёшь сверху вниз: нашёл в Magic UI — берёшь, не нашёл — ReactBits, потом Aceternity, и только если нигде нет — пишешь руками. Это экономит часы и держит качество.

**Адаптация под стиль — обязательна.** У каждого компонента дефолтная палитра (фиолетовая Magic UI, тёмная Aceternity). После взятия ВСЕГДА: подмени hex под стиль автора, подмени шрифты, подмени радиусы и тени. **Дефолтная палитра библиотеки в финальной работе = провал.**

---

## 1. Magic UI MCP (`mcp__magic-ui__*`)

**Что:** 150+ анимированных компонентов для лендингов. Лучший выбор для стандартных секций.

| Компонент | Когда использовать |
|-----------|-------------------|
| `marquee` | Лого-карусель клиентов, бесконечный скролл |
| `bento-grid` | Раскладка фич (мозаика разных размеров) |
| `animated-beam` | Визуализация связей, интеграций |
| `blur-fade` | Мягкое появление текста/блоков |
| `border-beam` | Подсветка границ карточек (premium) |
| `animated-grid-pattern` | Фон hero-секции |
| `shimmer-button` | CTA-кнопка с shimmer-эффектом |
| `animated-testimonials` | Отзывы с анимацией |
| `dock` | macOS-стиль dock для навигации |
| `number-ticker` | Анимация цифр (статистика, метрики) |
| `word-rotate` / `typing-animation` | Динамический текст в заголовках |
| `globe` | 3D глобус (для «глобальный охват») |
| `particles` | Фон с частицами |
| `magic-card` | Карточка с gradient border follow |
| `meteors` | Декоративный эффект для hero |

**Как искать / получить код / ставить:**
```
mcp__magic-ui__searchRegistryItems({ query: "marquee" })
mcp__magic-ui__getRegistryItem({ name: "marquee" })
```
```bash
npx shadcn@latest add "https://magicui.design/r/marquee"
```

---

## 2. ReactBits MCP (`mcp__reactbits__*`)

**Что:** 135+ компонентов. ЛУЧШИЕ WebGL-фоны.

| Background | Эффект | Когда |
|-----------|--------|-------|
| `Threads` | Анимированные нити | Hero на тёмном фоне |
| `Waves` | Волнообразный WebGL | Секция о продукте |
| `Noise` | Зернистость | Premium feel |
| `Aurora` | Северное сияние | Светлый премиальный стиль |
| `Squares` | Геометрическая сетка | Техничный раздел |
| `Lightning` | Молнии | Энергичная секция |
| `Particles` | Частицы | Фоновое оформление |
| `Ribbons` | Ленты | Декоративный фон |

**Другие сильные:** `BlobCursor`, `SplashCursor`, `SplitText` (посимвольная анимация), `TextPressure`, `PixelTransition`.

```
mcp__reactbits__search_components({ query: "background" })
```

---

## 3. Aceternity UI MCP (`mcp__aceternity-ui__*`)

**Что:** 200+ premium-компонентов. 3D, параллакс, свечения, spotlight.

| Компонент | Когда |
|-----------|-------|
| `spotlight` | Hero с лучом, следящим за мышью |
| `3d-card-effect` | Карточки с 3D-наклоном |
| `background-beams` | Лучи на фоне hero |
| `background-gradient` | Анимированный градиент |
| `hero-parallax` | Параллакс-hero с продуктами |
| `infinite-moving-cards` | Карусель отзывов/логотипов |
| `lamp` | «Лампа» — свечение сверху |
| `text-generate-effect` | Генеративное появление текста |
| `typewriter-effect` | Печатающий текст |
| `wavy-background` | Волнистый анимированный фон |
| `moving-border` | Движущаяся граница |
| `tracing-beam` | Линия, следующая за скроллом |
| `hover-border-gradient` | Градиент при наведении |

**Лучшие связки:**
- `spotlight` + `background-beams` = wow-hero
- `3d-card-effect` + `hover-border-gradient` = premium-карточки
- `hero-parallax` + `tracing-beam` = storytelling-лендинг

```
mcp__aceternity-ui__search_components({ query: "spotlight" })
```

---

## 4. 21st.dev Magic MCP (`mcp__21st-magic__*`)

**Что:** «v0 в твоём IDE» — генерация UI-компонентов из текстового описания.

**Когда:** быстрый прототип секции по описанию · нестандартный компонент, которого нет в библиотеках · нужен каркас (допилишь руками).

```
mcp__21st-magic__21st_magic_component_builder({
  message: "A hero section with gradient background, large heading, subtext, two CTA buttons"
})
```

**Хорошие промты:**
```
"A pricing section with 3 tiers, popular badge on middle card, toggle for monthly/yearly"
"A testimonial carousel with avatar, quote, name, role, and company logo"
"A feature grid 2x3 with icons, titles, descriptions, hover effect"
"A navbar with logo left, 4 links center, CTA button right, mobile hamburger"
```

**Ограничения:** генерит JSX + Tailwind (адаптируй под свой стек) · не знает про твой стиль — переставь цвета и шрифты · результат = стартовая точка, не финал.

---

## 5. Context7 MCP (`mcp__context7__*`)

**Что:** актуальная документация 9000+ библиотек прямо в контексте. Не устаревает.

**Когда:** нужен правильный API-вызов (Next.js App Router, Tailwind v4) · забыл синтаксис (GSAP ScrollTrigger, Motion) · хочешь убедиться что API актуален.

**Двухшаговый процесс (ОБА шага обязательны):**
```
// Шаг 1: найти ID библиотеки
mcp__context7__resolve-library-id({ libraryName: "next.js" })
// вернёт что-то вроде /vercel/next.js

// Шаг 2: запросить документацию по этому ID
mcp__context7__query-docs({
  context7CompatibleLibraryID: "/vercel/next.js",
  topic: "image optimization"
})
```

| Что нужно | libraryName | topic |
|-----------|------------|-------|
| Next.js Image | `next.js` | `image component` |
| Tailwind v4 | `tailwindcss` | `dark mode` / `custom colors` |
| Motion анимации | `motion` | `whileInView` / `variants` |
| GSAP ScrollTrigger | `gsap` | `scrolltrigger` |
| shadcn/ui кнопка | `shadcn-ui` | `button variants` |

---

## Матрица: какой MCP для чего

| Задача | Первый выбор | Второй выбор |
|--------|-------------|--------------|
| Hero-секция | Aceternity (`spotlight`, `beams`) | Magic UI (`grid-pattern`) |
| Фоновый эффект | ReactBits (WebGL backgrounds) | Aceternity (`wavy-background`) |
| Бегущая строка | Magic UI (`marquee`) | — |
| Карточки фич | Magic UI (`bento-grid`) | Aceternity (`3d-card`) |
| Отзывы | Magic UI (`animated-testimonials`) | Aceternity (`infinite-moving-cards`) |
| CTA-кнопка | Magic UI (`shimmer-button`) | Aceternity (`moving-border`) |
| Анимация текста | ReactBits (`SplitText`) | Aceternity (`text-generate-effect`) |
| Статистика/цифры | Magic UI (`number-ticker`) | — |
| Навигация | Magic UI (`dock`) | 21st Magic (генерация) |
| Нестандартное | 21st Magic (генерация) | Пиши сам |
| Доки/API | Context7 | — |

---

## Если MCP не подключены — нативный fallback

Не каждый офис имеет эти серверы. Без них — пишешь на нативном стеке, и это рабочий путь:

| Задача | Нативное решение |
|--------|------------------|
| Hero-фон | CSS-градиенты + `<canvas>`/SVG-паттерн, либо `<video>` + overlay |
| WebGL-фон | свой шейдер или статичный градиент-mesh (image-gen фон) |
| Bento-grid | Tailwind `grid` + glass-карточки |
| Кнопка с эффектом | Tailwind `animate-pulse` + `shadow-[color]` + hover transition |
| Анимация появления | Motion `whileInView` (npm `motion`) |
| Карусель | свой компонент на Motion + `useSpring`, либо CSS scroll-snap |
| Smooth scroll | Lenis (npm `lenis`) |
| Иконки | Lucide React (`lucide-react`) |

Перед написанием руками — открой `component-decision-matrix.md`, там для каждой задачи есть колонка решения. Если у автора подключены MCP — бери из библиотек; если нет — нативный путь из этой таблицы.
