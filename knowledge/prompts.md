---
owner: Designer
---

# Промты для AI-генерации изображений

## Инструменты

| Инструмент | Когда использовать |
|------------|--------------------|
| **Локальная/облачная модель по умолчанию** | Основной движок генерации (настраивается в `skills/image-gen/`). Иллюстрации, обложки, атмосферные фоны |
| **GPT (`gpt-image-2`)** | По явной просьбе «через GPT» |
| **Ideogram** | Когда нужен текст в изображении (хотя текст лучше накладывать в коде) |
| **Replicate API** | Спец-операции: img2img, flux, upscale (Real-ESRGAN). По запросу |

---

## Базовый промт-шаблон (под выбранный стиль)

Структура промта = `[описание концепции] + [фон/палитра из стиля] + [главный элемент] + [язык стиля] + [композиция] + [no text] + [aspect ratio]`.

**Пример — тёмный контент-стиль (чёрный фон + glow):**
```
[ОПИСАНИЕ], pure black background #0a0a0a, [ГЛАВНЫЙ ЭЛЕМЕНТ], blue rim light glow #0075FF, architectural precision, cinematic, minimal composition, no people, no text --ar 16:9
```

**Пример — hero-фон сайта:**
```
Abstract dark gradient background with subtle deep blue and midnight mesh, minimal, clean, 8k, no text --ar 16:9
```

**Пример — flat-иллюстрация фичи:**
```
Flat vector illustration of [КОНЦЕПЦИЯ], modern minimal style, [ПАЛИТРА из стиля], restrained --ar 1:1
```

**Пример — текстура:**
```
Subtle noise texture, [ЦВЕТ фона] background, grain effect, minimal, abstract --ar 16:9
```

> Палитру и hex-коды бери из своего стиля (`styles.md` / `overrides.md`), не хардкодь чужие.

---

## Типовые промты по задачам (универсальные)

| Задача | Промт-шаблон |
|--------|--------------|
| Hero фон | `Abstract dark gradient background with subtle [ЦВЕТ] mesh, minimal, clean, 8k` |
| Иллюстрация фичи | `Flat vector illustration of [concept], modern minimal style, [ПАЛИТРА]` |
| Аватар/персонаж | `Professional portrait illustration, clean lines, modern flat style, neutral background` |
| Текстура | `Subtle noise texture, [ЦВЕТ] background, grain effect, minimal` |
| Product shot | `Clean product mockup on gradient background, professional lighting, modern minimal` |

---

## Запрещённые стили (AI-слоп)

- Стоковые улыбчивые люди в офисе
- Кислотные радужные цвета
- Мотивационный кринж («success», «win», «hustle»)
- Трендовые элементы, которые устареют за 3 месяца
- Глянцевые «футуристичные» голограммы-градиенты

---

## Технический пайплайн (Replicate API — по запросу)

### Быстрая генерация (flux-schnell)
```bash
curl -s -X POST "https://api.replicate.com/v1/models/black-forest-labs/flux-schnell/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait" \
  -d '{"input": {"prompt": "ПРОМТ", "aspect_ratio": "16:9", "output_format": "jpg", "output_quality": 95}}'
```

### Upscale hero/фонов через Real-ESRGAN (для печатных/больших hero)
Базовая генерация ~1344x768 → upscale 4x → ~5376x3072.

### Важные ограничения
- Текст на изображениях будет кривым → генерируй фон, текст добавляй в коде/ImageMagick
- Многие модели не генерят портреты напрямую → используй img2img с референсом
- Идентичность лица модели НЕ держат — для этого нужна face-preserving модель (отдельный режим)
