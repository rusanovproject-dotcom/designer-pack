---
owner: Designer
---

# Playbook: создание лендинга от 0 до готового

Пошаговый гайд. Каждый шаг = конкретные действия.

---

## Шаг 0. Подготовка

### 0.1 Бренд
```
1. Прочитай свой стиль: knowledge/styles.md + overrides.md
2. Если фирменного стиля ещё нет → собери его с автором (палитра, шрифты, настроение)
3. Извлеки: цвета, шрифты, радиусы, стиль
```

### 0.2 Стек (уже настроен)
```bash
# Новый проект:
npx create-next-app@latest --typescript --tailwind --app --src-dir
npm install motion gsap lenis lucide-react
npx shadcn@latest init
```

### 0.3 Tailwind конфиг
Прописать CSS-переменные из стиля (styles.md / overrides.md) в `globals.css`.
Подключить шрифты: Inter (основной) + Space Grotesk (акцент).

---

## Шаг 1. Структура секций

Стандартная структура SaaS/коучинг лендинга:

```
1. Navbar        — лого + навигация + CTA
2. Hero          — главный оффер, CTA, визуал
3. Social Proof  — логотипы клиентов / "как видели в"
4. Problem       — боль аудитории
5. Solution      — как продукт решает
6. Features      — 3-6 ключевых фич (bento grid)
7. How it works  — 3 шага
8. Testimonials  — отзывы
9. Pricing       — тарифы
10. FAQ          — вопросы-ответы
11. CTA          — финальный призыв
12. Footer       — ссылки, контакты, соцсети
```

---

## Шаг 2. Секция за секцией

### 2.1 Navbar
**Компоненты:** shadcn `NavigationMenu` или Aceternity `floating-navbar`
**Правила:**
- Лого слева (Space Grotesk, font-light)
- 3-5 ссылок по центру
- CTA-кнопка справа (pill, shimmer)
- Sticky: `sticky top-0 z-50 backdrop-blur-md bg-white/80`
- Mobile: hamburger menu

### 2.2 Hero
**Компоненты:** Aceternity `spotlight` / Magic UI `animated-grid-pattern` + `shimmer-button`
**Структура:**
```
[Фон: WebGL/spotlight/grid]
  [Container max-w-5xl mx-auto text-center]
    [Badge: "Новое" или категория]
    [H1: gradient text, font-light, text-5xl md:text-7xl]
    [P: text-slate-600, max-w-[640px] mx-auto]
    [Buttons: primary + ghost]
    [Social proof mini: аватары + "500+ клиентов"]
```
**Анимация:** fade-up на каждом элементе, stagger 0.1s

### 2.3 Social Proof (логотипы)
**Компоненты:** Magic UI `marquee`
**Правила:**
- Логотипы серые (grayscale, opacity-50, hover:opacity-100)
- Бесконечный скролл в 2 ряда (reverse на втором)
- Текст сверху: "Нам доверяют 500+ компаний"

### 2.4 Problem
**Компоненты:** простой текст + иконки
**Структура:**
```
[Container]
  [H2: "Знакомо?"]
  [Grid 2 cols: проблемы с иконками ❌]
```
**Анимация:** fade-up, stagger

### 2.5 Solution
**Компоненты:** Aceternity `lamp` или split layout (текст + визуал)
**Структура:**
```
[Container]
  [Grid 2 cols]
    [Текст: H2 + описание + bullet points ✓]
    [Визуал: скриншот/image-gen/3d]
```

### 2.6 Features (bento grid)
**Компоненты:** Magic UI `bento-grid`
**Правила:**
- 3-6 фич максимум
- Каждая: иконка + заголовок + описание
- Размеры ячеек: 1 большая (span-2) + остальные стандарт
- Hover: translateY(-4px) + shadow
- Featured карточка: `border-beam`

### 2.7 How it works
**Компоненты:** Aceternity `tracing-beam` или numbered steps
**Структура:**
```
[Container]
  [H2: "Как это работает"]
  [3 шага: число + заголовок + описание + визуал]
```
**Анимация:** GSAP scrub или Motion stagger

### 2.8 Testimonials
**Компоненты:** Magic UI `animated-testimonials` или Aceternity `infinite-moving-cards`
**Правила:**
- Аватар + имя + роль + цитата
- 3-6 отзывов
- Автопрокрутка или карусель

### 2.9 Pricing
**Компоненты:** 21st Magic генерация + кастомизация
**Структура:**
```
[Container]
  [Toggle: месяц/год]
  [Grid 3 cols]
    [Тариф 1: базовый]
    [Тариф 2: рекомендуемый — выделен border-beam]
    [Тариф 3: премиум]
```
**Правила:**
- Рекомендуемый = визуально выделен (border, badge "Популярный")
- CTA на каждом тарифе
- Фичи с галочками

### 2.10 FAQ
**Компоненты:** shadcn `Accordion`
**Правила:**
- 5-8 вопросов
- Открывается один за раз
- Plus/minus иконка

### 2.11 CTA (финальный)
**Компоненты:** Aceternity `lamp` + Magic UI `shimmer-button`
**Структура:**
```
[Фон: gradient или lamp-эффект]
  [H2: "Готов начать?"]
  [P: одна строка]
  [CTA button: большая, shimmer]
```

### 2.12 Footer
**Компоненты:** 21st Magic генерация или HyperUI
**Структура:**
```
[Container]
  [Grid 4 cols]
    [Лого + описание + соцсети]
    [Продукт: ссылки]
    [Компания: ссылки]
    [Контакты: email, телефон]
  [Divider]
  [Copyright]
```

---

## Шаг 3. Responsive

### Breakpoints
| Viewport | Tailwind | Что проверять |
|----------|---------|---------------|
| 375px | default (mobile) | Всё в 1 колонку, текст читаемый |
| 768px | `md:` | 2 колонки где нужно, navbar |
| 1024px | `lg:` | 3 колонки, полная навигация |
| 1280px | `xl:` | Max-width контейнера |

### Правила responsive
- Mobile-first: пиши для mobile, добавляй `md:` и `lg:`
- Grid: `grid-cols-1 md:grid-cols-2 lg:grid-cols-3`
- Текст: `text-3xl md:text-5xl lg:text-7xl`
- Padding: `px-4 md:px-8 lg:px-12`
- Hero image: `hidden md:block` или stack на mobile
- Hamburger: `md:hidden` для mobile menu

---

## Шаг 4. Performance checklist

### Перед отдачей
- [ ] Images: Next.js `<Image>` с `width`/`height` или `fill`, format webp
- [ ] Fonts: `next/font` (не Google Fonts CDN)
- [ ] "use client" только где нужно (анимации, interactivity)
- [ ] Lazy load: секции ниже fold — `whileInView` вместо `animate`
- [ ] Bundle: проверь что не тянешь всю библиотеку (tree-shaking)
- [ ] GSAP: `ScrollTrigger.kill()` в cleanup useEffect
- [ ] Lenis: `lenis.destroy()` в cleanup
- [ ] Нет CLS (Cumulative Layout Shift): заданы размеры для картинок
- [ ] Нет unused imports
- [ ] Lighthouse: aim for 90+ Performance

### Оптимизация картинок
```tsx
// ПРАВИЛЬНО:
import Image from "next/image";
<Image src="/images/hero.webp" alt="Hero" width={1920} height={1080} priority />

// Для фона:
<Image src="/images/bg.webp" alt="" fill className="object-cover" priority={false} />
```

---

## Шаг 5. Screenshot Loop

После каждой секции:
1. `npm run dev` (если не запущен)
2. Сделай скриншот через скилл `webapp-testing` (Playwright)
3. Сравни с референсом (если есть)
4. Исправь spacing, цвета, пропорции
5. Финальный скриншот → продолжай

---

## Чек-лист готовности

- [ ] Все секции на месте
- [ ] Токены стиля используются (не хардкод)
- [ ] Responsive: 375px, 768px, 1280px проверены
- [ ] Анимации: entrance + hover + scroll
- [ ] Accessibility: alt, contrast, focus
- [ ] Performance: images optimized, no CLS
- [ ] Код: clean, components split, no inline styles
