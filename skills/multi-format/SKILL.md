---
name: multi-format
description: >
  Нарезка одного изображения в несколько форматов для разных платформ.
  Use this skill when: нужен визуал для нескольких платформ, адаптация под размеры,
  пакетная обработка, одна картинка -> несколько размеров.
  MANDATORY TRIGGERS: адаптируй, нарежь, все размеры, для всех платформ,
  адаптивный, пакет форматов, нарезка.
---

# Multi-Format — Один визуал -> несколько размеров

## Вход
- Исходное изображение (путь к файлу)
- Целевые платформы (Telegram, сайт, VK, YouTube) или конкретные размеры
- Бренд (для выбора overlay-стиля если нужно)

## Шаги

### 1. Определи набор форматов
Стандартные пакеты:

**Telegram-пакет:**
| Формат | Размер | Gravity |
|--------|--------|---------|
| Обложка | 1280x720 | center |
| Карточка | 1080x1080 | center |
| Сторис | 1080x1920 | center-top |

**Сайт-пакет:**
| Формат | Размер | Gravity |
|--------|--------|---------|
| Hero desktop | 1920x1080 | center |
| Hero mobile | 750x1200 | center-top |
| OG-image | 1200x630 | center |
| Блог-превью | 800x600 | center |

**VK-пакет:**
| Формат | Размер | Gravity |
|--------|--------|---------|
| Обложка группы | 1590x400 | center |
| Обложка поста | 1200x630 | center |
| Шаблон поста | 1200x900 | center |

**YouTube-пакет:**
| Формат | Размер | Gravity |
|--------|--------|---------|
| Обложка канала | 2560x1440 | center |
| Превью видео | 1280x720 | center |

### 2. Генерация через ImageMagick
```bash
# Входной файл
SRC="/tmp/source-image.jpg"
OUT_DIR="/tmp/multi-format"
mkdir -p "$OUT_DIR"

# Telegram-пакет
magick "$SRC" -resize 1280x720^ -gravity center -extent 1280x720 "$OUT_DIR/tg-cover.jpg"
magick "$SRC" -resize 1080x1080^ -gravity center -extent 1080x1080 "$OUT_DIR/tg-card.jpg"
magick "$SRC" -resize 1080x1920^ -gravity north -extent 1080x1920 "$OUT_DIR/tg-story.jpg"

# Сайт-пакет
magick "$SRC" -resize 1920x1080^ -gravity center -extent 1920x1080 "$OUT_DIR/hero-desktop.jpg"
magick "$SRC" -resize 750x1200^ -gravity north -extent 750x1200 "$OUT_DIR/hero-mobile.jpg"
magick "$SRC" -resize 1200x630^ -gravity center -extent 1200x630 "$OUT_DIR/og-image.jpg"
magick "$SRC" -resize 800x600^ -gravity center -extent 800x600 "$OUT_DIR/blog-preview.jpg"

# WebP версии для сайта
magick "$OUT_DIR/hero-desktop.jpg" -quality 85 "$OUT_DIR/hero-desktop.webp"
magick "$OUT_DIR/hero-mobile.jpg" -quality 85 "$OUT_DIR/hero-mobile.webp"
magick "$OUT_DIR/og-image.jpg" -quality 85 "$OUT_DIR/og-image.webp"
```

### 3. Отправь превью в Telegram
```bash
source ./.env   # путь к своему .env с ADMIN_BOT_TOKEN / ADMIN_CHAT_ID
for f in "$OUT_DIR"/*.jpg; do
  curl -s -X POST "https://api.telegram.org/bot${ADMIN_BOT_TOKEN}/sendPhoto" \
    -F "chat_id=${ADMIN_CHAT_ID}" \
    -F "photo=@$f" \
    -F "caption=$(basename $f)"
done
```

### 4. Self-check
- [ ] Все форматы сгенерированы (ls $OUT_DIR)
- [ ] Ключевой объект не обрезан (особенно в 9:16 и 1:1)
- [ ] WebP версии для сайта созданы
- [ ] Вес файлов: jpg < 500KB, webp < 300KB
- [ ] Проверь gravity для вертикальных форматов — центральный объект может быть срезан снизу

## Выход
Директория с файлами для всех платформ + превью в Telegram.

## Пример

**Вход:** "Нарежь hero-изображение для Telegram и сайта"

**Действие:**
```bash
SRC="/tmp/hero-final.jpg"
OUT_DIR="/tmp/multi-format"
mkdir -p "$OUT_DIR"
magick "$SRC" -resize 1280x720^ -gravity center -extent 1280x720 "$OUT_DIR/tg-cover.jpg"
magick "$SRC" -resize 1080x1080^ -gravity center -extent 1080x1080 "$OUT_DIR/tg-card.jpg"
magick "$SRC" -resize 1080x1920^ -gravity north -extent 1080x1920 "$OUT_DIR/tg-story.jpg"
magick "$SRC" -resize 1920x1080^ -gravity center -extent 1920x1080 "$OUT_DIR/hero-desktop.jpg"
magick "$SRC" -resize 750x1200^ -gravity north -extent 750x1200 "$OUT_DIR/hero-mobile.jpg"
magick "$SRC" -resize 1200x630^ -gravity center -extent 1200x630 "$OUT_DIR/og-image.jpg"
magick "$OUT_DIR/hero-desktop.jpg" -quality 85 "$OUT_DIR/hero-desktop.webp"
magick "$OUT_DIR/hero-mobile.jpg" -quality 85 "$OUT_DIR/hero-mobile.webp"
```

**Выход:** 8 файлов (tg-cover, tg-card, tg-story, hero-desktop, hero-mobile, og-image + WebP) в /tmp/multi-format/
