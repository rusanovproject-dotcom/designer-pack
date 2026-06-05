---
owner: Designer
---

# Промт-шаблоны для генерации

Готовые промты для 21st.dev Magic MCP и image-gen скилла.

---

## 1. Промты для 21st.dev Magic (генерация UI)

### Hero-секции

```
A hero section for a coaching platform. Dark gradient background (#0f172a to #1e1b4b).
Large heading with gradient text (indigo to purple). Subheading in muted gray.
Two buttons: primary pill gradient button "Начать" and ghost button "Подробнее".
Small social proof below: 5 stacked avatars + "500+ клиентов".
Minimal, premium, lots of whitespace.
```

```
A light hero section for an AI productivity tool. White background with subtle grid pattern.
Centered layout. Badge "Новое" above heading. Large light-weight heading.
Description text max 2 lines. One primary CTA button with shimmer effect.
Below: a browser mockup showing the dashboard. Clean, airy, modern.
```

### Features (Bento Grid)

```
A bento grid features section with 6 cards. 2 large cards span 2 columns, 4 regular.
Each card: icon (lucide style), title, short description.
Glass morphism cards: white/45 background, blur, white border.
Hover: lift up slightly with shadow increase.
Cards: AI Analytics, Smart Calendar, Team Chat, Integrations, Reports, Mobile App.
```

### Pricing

```
A pricing section with 3 tiers: Basic ($29/mo), Pro ($79/mo, recommended), Enterprise (custom).
Toggle for monthly/yearly (yearly has "Save 20%" badge).
Pro card is highlighted with a gradient border and "Most Popular" badge.
Each card: price, feature list with checkmarks, CTA button.
Clean, minimal design with subtle shadows.
```

### Testimonials

```
A testimonial section with 3 cards in a row. Each card:
- Quote text in italics
- Avatar (circle), name, role, company
- 5 stars rating
Glass cards with subtle border. Auto-scrolling carousel on mobile.
Section title: "Что говорят клиенты"
```

### FAQ

```
An FAQ section with accordion. 6 questions about an AI coaching platform.
Clean design, plus/minus icons, smooth open/close animation.
Section title centered, questions left-aligned in a max-w-3xl container.
```

### Footer

```
A minimal footer with 4 columns:
1. Logo + one-line description + social icons (Telegram, Instagram, YouTube)
2. Product: Features, Pricing, Integrations, Changelog
3. Company: About, Blog, Careers, Contact
4. Legal: Privacy, Terms, Cookies
Bottom: divider line + copyright 2026.
Dark background, light text.
```

### Navbar

```
A floating navbar for a SaaS product. Logo left, 4 nav links center
(Product, Pricing, Blog, Contact), CTA button "Get Started" right.
Sticky, backdrop-blur, white/80 background, subtle bottom border.
Mobile: hamburger icon, slide-down menu.
```

---

## 2. Промты для /image-gen (Replicate)

### Hero-фоны

```
Abstract dark gradient background with subtle purple and blue aurora lights,
minimal noise texture, clean composition, 8k quality, dark moody atmosphere
```

```
Light ethereal gradient background, soft blue and white tones, ice crystal texture,
subtle glass refraction effect, clean minimal, Arctic cold light aesthetic, 8k
```

```
Abstract mesh gradient background, deep indigo to violet transition,
subtle geometric grid overlay, futuristic minimal, clean dark, 8k quality
```

```
Soft light background with flowing aurora borealis in pale blue and lavender,
minimal ethereal atmosphere, frosted glass effect, premium clean, 8k
```

### Иллюстрации фич

```
Flat vector illustration of AI brain with neural network connections,
modern minimal style, gradient purple and blue on white background,
clean lines, geometric shapes, professional
```

```
Isometric illustration of a smart calendar with AI assistant,
modern flat design, soft shadows, vibrant indigo and teal accents,
white background, clean professional style
```

```
Minimal line art illustration of team collaboration through screens,
thin elegant lines, indigo accent color, white background,
modern tech style, professional
```

### Product shots

```
Clean laptop mockup showing a dashboard interface on gradient background,
professional studio lighting, soft shadow, modern minimal,
indigo to purple gradient backdrop, 8k quality
```

```
Floating smartphone mockup with chat interface screen,
clean white background, soft drop shadow, minimal,
professional product photography style, 8k
```

### Текстуры и паттерны

```
Subtle noise grain texture, dark charcoal background,
fine film grain effect, minimal, seamless tileable pattern
```

```
Geometric dot grid pattern, light gray on white,
subtle minimal, clean modern, seamless tileable, technical drawing style
```

### Абстрактные элементы

```
Abstract 3D glass sphere with internal aurora light refraction,
floating in dark space, volumetric lighting, hyperrealistic,
minimal composition, 8k quality
```

```
Abstract flowing silk ribbons in gradient indigo to purple,
floating in dark space, soft studio lighting, elegant minimal,
luxury premium feel, 8k quality
```

---

## 3. Промты для img2img стилизации

### Стилизация фото в Arctic Cold Light
```
Restyle this photo in cold ethereal aesthetic: cool blue tones,
soft diffused lighting, subtle grain, high contrast, modern editorial,
ice crystal color palette, professional minimal
```

### Стилизация в иллюстрацию
```
Convert to modern flat vector illustration style,
clean geometric shapes, limited color palette (indigo, slate, white),
thin outlines, professional tech illustration, white background
```

### Стилизация портрета
```
Professional headshot with soft studio lighting,
neutral background with subtle gradient, sharp focus on face,
warm skin tones, editorial portrait style, high quality
```

---

## 4. Aspect Ratios — когда какой

| Элемент | Ratio | Размер после upscale |
|---------|-------|---------------------|
| Hero-фон | `16:9` | 5376x3024 |
| Карточка фичи | `1:1` | 2048x2048 |
| Product shot | `4:3` | 4032x3024 |
| Mobile preview | `9:16` | 3024x5376 |
| Blog cover | `16:9` | 5376x3024 |
| Favicon/icon | `1:1` | 512x512 (resize) |
| OG image | `1.91:1` | 2400x1256 (resize) |

---

## 5. Правила промтов

### Делай
- Описывай стиль: "minimal", "clean", "professional", "modern"
- Указывай цвета: "indigo and purple", "cool blue tones"
- Добавляй качество: "8k", "high quality", "professional"
- Указывай композицию: "centered", "floating", "on white background"
- Будь конкретным: "glass sphere" лучше чем "abstract shape"

### Не делай
- Не пиши текст на картинках (будет кривой) — текст в коде
- Не генерь лица напрямую (nano-banana отказывает) — используй img2img
- Не делай слишком длинные промты (>100 слов) — модель теряет фокус
- Не забывай aspect_ratio — по умолчанию 1:1, а нужен 16:9 для hero
