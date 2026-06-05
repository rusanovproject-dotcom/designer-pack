---
owner: Designer
---

# Матрица решений: что использовать

Быстрый справочник. Читай сверху вниз — найди задачу, бери решение.

---

## Hero-секции

| Тип hero | Решение | MCP/npm |
|----------|---------|---------|
| Spotlight за мышью | `spotlight` + `background-beams` | Aceternity UI |
| Сетка на фоне | `animated-grid-pattern` + gradient overlay | Magic UI |
| WebGL фон | `Aurora` / `Threads` / `Waves` | ReactBits |
| Параллакс с продуктами | `hero-parallax` | Aceternity UI |
| Частицы | `particles` | Magic UI или tsParticles |
| Видео-фон | `<video>` + gradient overlay | Нативный HTML |
| Свечение сверху | `lamp` | Aceternity UI |
| Генеративный фон | `/image-gen` -> custom bg | Replicate |

## Текст и заголовки

| Эффект | Решение | MCP/npm |
|--------|---------|---------|
| Gradient text | `bg-gradient-to-r bg-clip-text text-transparent` | Tailwind CSS |
| Печатающий текст | `typewriter-effect` | Aceternity UI |
| Ротация слов | `word-rotate` | Magic UI |
| Посимвольное появление | `SplitText` | ReactBits |
| Генеративное появление | `text-generate-effect` | Aceternity UI |
| Blur-появление | `blur-fade` | Magic UI |
| Счётчик цифр | `number-ticker` | Magic UI |

## Карточки и сетки

| Тип | Решение | MCP/npm |
|-----|---------|---------|
| Bento grid (фичи) | `bento-grid` | Magic UI |
| 3D-карточка с наклоном | `3d-card-effect` | Aceternity UI |
| Карточка с gradient border | `magic-card` | Magic UI |
| Карточка с hover glow | `hover-border-gradient` | Aceternity UI |
| Карточка с border beam | `border-beam` | Magic UI |
| Простая карточка | shadcn `Card` + glass style | shadcn/ui |

## Кнопки и CTA

| Эффект | Решение | MCP/npm |
|--------|---------|---------|
| Shimmer/блеск | `shimmer-button` | Magic UI |
| Moving border | `moving-border` | Aceternity UI |
| Magnetic (тянется к курсору) | custom + Motion `useSpring` | Motion |
| Pulse glow | `animate-pulse` + `shadow-[color]` | Tailwind CSS |
| Стандартный pill | shadcn `Button` + `rounded-full` | shadcn/ui |

## Прокрутка и скролл

| Эффект | Решение | npm |
|--------|---------|-----|
| Smooth scroll | Lenis | `lenis` |
| Scroll-triggered анимация | GSAP ScrollTrigger | `gsap` |
| Pin секция при скролле | GSAP ScrollTrigger `pin: true` | `gsap` |
| Parallax при скролле | GSAP ScrollTrigger + `y` transform | `gsap` |
| Scrub анимация (привязка к скроллу) | GSAP `scrub: true` | `gsap` |
| Progress bar скролла | `tracing-beam` | Aceternity UI |
| Появление при скролле | Motion `whileInView` | `motion` |

## Логотипы и социальное

| Тип | Решение | MCP/npm |
|-----|---------|---------|
| Бегущая строка логотипов | `marquee` | Magic UI |
| Карусель отзывов | `animated-testimonials` | Magic UI |
| Бесконечная карусель карточек | `infinite-moving-cards` | Aceternity UI |
| Аватары стопкой | `avatar-circles` | Magic UI |

## Навигация

| Тип | Решение | MCP/npm |
|-----|---------|---------|
| Floating navbar | `floating-navbar` | Aceternity UI |
| Dock (macOS) | `dock` | Magic UI |
| Animated tabs | `tabs` | Aceternity UI |
| Стандартный navbar | shadcn `NavigationMenu` | shadcn/ui |

## Фоны и декор

| Эффект | Решение | MCP/npm |
|--------|---------|---------|
| WebGL потоки | `Threads` | ReactBits |
| Волны | `Waves` | ReactBits |
| Северное сияние | `Aurora` | ReactBits |
| Сетка точек | `dot-pattern` | Magic UI |
| Сетка линий | `animated-grid-pattern` | Magic UI |
| Метеоры | `meteors` | Magic UI |
| Лучи | `background-beams` | Aceternity UI |
| Градиент анимированный | `background-gradient` | Aceternity UI |
| Noise/зернистость | CSS `background-image: url(noise.svg)` | Нативный |
| Частицы | `particles` / tsParticles | Magic UI / npm |
| Ripple | `ripple` | Magic UI |

## Иконки

| Тип | Решение | npm |
|-----|---------|-----|
| Стандартные иконки | Lucide React (дефолт shadcn) | `lucide-react` |
| Анимированные иконки | lucide-animated | `lucide-animated` |
| Большой набор стилей | Phosphor Icons (6 стилей) | `@phosphor-icons/react` |
| Микро-интеракции | React UseAnimations (Lottie) | `react-useanimations` |

## Изображения

| Задача | Решение | Скилл |
|--------|---------|-------|
| Hero-фон | `/image-gen` -> upscale -> webp | image-gen + image-process |
| Product shot | `/image-gen` -> remove bg -> gradient bg | image-gen + image-process |
| Иллюстрация | `/image-gen` (flat vector style) | image-gen |
| Объект без фона | `/image-gen` -> `/image-process` remove bg | image-process |
| Стилизация фото | `/image-gen` img2img с референсом | image-gen |

---

## Быстрые рецепты (copy-paste решения)

### "Сделай лендинг за 2 часа"
1. Hero: Aceternity `spotlight` + Magic UI `shimmer-button`
2. Логотипы: Magic UI `marquee`
3. Фичи: Magic UI `bento-grid`
4. Отзывы: Magic UI `animated-testimonials`
5. CTA: Aceternity `lamp` + `shimmer-button`
6. Footer: 21st Magic генерация

### "Сделай wow-hero"
- Aceternity `spotlight` + `background-beams`
- Motion `fade-up` на заголовке
- Magic UI `word-rotate` в подзаголовке
- ReactBits `Aurora` на фоне (Arctic Cold Light style)

### "Карточки фич с анимацией"
- Magic UI `bento-grid` (layout)
- Motion `staggerChildren` (появление)
- Hover: `translateY(-4px)` + `shadow` increase
- Border: `border-beam` на featured карточке

### "Секция с цифрами"
- Magic UI `number-ticker` для каждой цифры
- Motion `whileInView` для триггера
- Grid: `grid-cols-2 md:grid-cols-4`
- Glass карточки с иконками

### "Страница с длинным скроллом"
- Lenis smooth scroll (глобально)
- GSAP ScrollTrigger на каждой секции
- Motion `whileInView` для мелких элементов
- Aceternity `tracing-beam` для progress
