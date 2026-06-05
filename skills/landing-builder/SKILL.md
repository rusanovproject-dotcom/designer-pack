# Landing Builder

## Триггеры
"создай лендинг", "сверстай лендинг", "landing page", "новый лендинг", "лендинг с нуля"

## Входные данные
- Контент: заголовки, тексты, CTA (обязательно)
- Референсы: скриншоты или ссылки (опционально)
- Стиль: из `knowledge/styles.md` + `overrides.md` (читается автоматически)

## Пайплайн

### Шаг 0: Подготовка
1. Прочитай токены стиля из `../../knowledge/styles.md` + `../../overrides.md` — цвета, шрифты, радиусы
2. Прочитай `../../knowledge/component-decision-matrix.md` — выбор компонентов
3. Если фирменного стиля ещё нет — собери его с автором (палитра, шрифты, настроение)
4. Подготовь стек: Next.js 14+ App Router, TypeScript, Tailwind CSS v4, shadcn/ui

### Шаг 1: Структура секций
Стандартный порядок:
```
1. Navbar        — лого + навигация + CTA
2. Hero          — главный оффер, CTA, визуал
3. Social Proof  — логотипы / "как видели в"
4. Problem       — боль аудитории
5. Solution      — как продукт решает
6. Features      — 3-6 фич (bento grid)
7. How it works  — 3 шага
8. Testimonials  — отзывы
9. Pricing       — тарифы
10. FAQ          — вопросы-ответы
11. CTA          — финальный призыв
12. Footer       — ссылки, контакты
```

### Шаг 2: Секция за секцией
Для каждой секции:
1. Выбери компонент из MCP (Magic UI -> ReactBits -> Aceternity)
2. Собери секцию
3. Добавь анимации (Motion whileInView + hover + stagger)
4. Screenshot Loop: dev-сервер -> скриншот -> сравнение -> фикс

### Шаг 3: Responsive
Проверь на 3 breakpoints: 375px, 768px, 1280px.
Mobile-first: пиши для mobile, добавляй `md:` и `lg:`.

### Шаг 4: Performance
- Next.js `<Image>` для всех картинок
- `next/font` для шрифтов
- `"use client"` только где нужно
- Lazy load секций ниже fold
- Cleanup GSAP/Lenis в useEffect

### Шаг 5: Полировка
- Gradient text, glow, noise, shadows, border-beam
- Entrance + hover + scroll анимации
- Accessibility: alt, contrast, focus

## Выходные данные
- Готовый лендинг из компонентов в `components/`
- Каждый компонент — отдельный файл
- Responsive на 375px, 768px, 1280px
- Performance: Lighthouse 90+
