---
name: image-process
description: >
  Обработка изображений: remove bg (PNG прозрачный), вырезание объектов по тексту (Grounded SAM),
  inpainting, outpainting, upscale, resize, compose. Полный пайплайн от генерации до готового ассета.
  Use this skill when: убрать фон, вырезать объект, заменить фон, расширить картинку, наложить слои.
  MANDATORY TRIGGERS: убери фон, вырежи, remove bg, прозрачный, inpaint, замени фон, расширь.
---

# Обработка изображений

Replicate API (облако) + ImageMagick (локально). Все операции через curl + bash.

## Требования
- `REPLICATE_API_TOKEN` — в env / `.env` (не в коде)
- `imagemagick` — `brew install imagemagick` (уже установлен)
- `ADMIN_BOT_TOKEN` + `ADMIN_CHAT_ID` — в `.env` (опционально, для отправки в Telegram-бот)

## Хелпер: парсинг Replicate-ответа
```bash
# Используй для ВСЕХ Replicate-ответов
parse_replicate() {
  python3 -c "
import sys, json
data = json.loads(sys.stdin.read(), strict=False)
if data.get('status') == 'failed':
    print('ERROR: ' + str(data.get('error', 'unknown')), file=sys.stderr); sys.exit(1)
output = data.get('output', '')
if isinstance(output, str): print(output)
elif isinstance(output, dict): print(output.get('url', ''))
elif isinstance(output, list): print(output[0] if output else '')
else: print(output or '')
"
}
```

---

## 1. Remove Background → PNG с прозрачным фоном

**851-labs/background-remover** — $0.0005, ~3 сек

```bash
# Из URL
RESPONSE=$(curl -s -X POST "https://api.replicate.com/v1/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait" \
  -d '{
    "version": "a029dff38972b5fda4ec5d75d7d1cd25aeff621d2cf4946a41055d7db66b80bc",
    "input": {
      "image": "URL_ИЗОБРАЖЕНИЯ",
      "output_format": "rgba"
    }
  }')
RESULT_URL=$(echo "$RESPONSE" | parse_replicate)
curl -s -o /tmp/no-bg.png "$RESULT_URL"
```

**Из локального файла:**
```bash
python3 -c "
import json, base64
with open('/tmp/source.jpg', 'rb') as f:
    img = base64.b64encode(f.read()).decode()
data = {
    'version': 'a029dff38972b5fda4ec5d75d7d1cd25aeff621d2cf4946a41055d7db66b80bc',
    'input': {'image': f'data:image/jpeg;base64,{img}', 'output_format': 'rgba'}
}
with open('/tmp/rembg-req.json', 'w') as f:
    json.dump(data, f)
"
RESPONSE=$(curl -s -X POST "https://api.replicate.com/v1/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait" \
  -d @/tmp/rembg-req.json)
```

**output_format варианты:** `rgba` (прозрачный), `map` (маска), `green`, `white`, `blur`, `#FF0000` (hex)

---

## 2. Вырезание объекта по тексту (Grounded SAM)

**schananas/grounded_sam** — $0.003, ~3 сек. Пишешь "the laptop" — вырезает ноутбук.

```bash
RESPONSE=$(curl -s -X POST "https://api.replicate.com/v1/models/schananas/grounded_sam/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait" \
  -d '{
    "input": {
      "image": "URL",
      "text_prompt": "the red car",
      "box_threshold": 0.3,
      "text_threshold": 0.25
    }
  }')
```

---

## 3. Inpainting (замена части изображения)

**flux-fill-pro** — $0.05, ~15 сек. Маска: чёрное=сохранить, белое=перерисовать.

```bash
RESPONSE=$(curl -s -X POST "https://api.replicate.com/v1/models/black-forest-labs/flux-fill-pro/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait" \
  -d '{
    "input": {
      "image": "URL",
      "mask": "URL_МАСКИ",
      "prompt": "a modern office background",
      "guidance": 30,
      "steps": 50
    }
  }')
```

---

## 4. Outpainting (расширение границ)

**bria-ai/expand-image** — $0.01

```bash
RESPONSE=$(curl -s -X POST "https://api.replicate.com/v1/models/bria-ai/expand-image/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait" \
  -d '{"input": {"image": "URL", "aspect_ratio": "16:9"}}')
```

---

## 5. Upscale

| Модель | Для чего | Цена |
|--------|----------|------|
| `nightmareai/real-esrgan` | Универсальный 4x | $0.005 |
| `recraft-ai/recraft-crisp-upscale` | Чёткие линии, текст | $0.01 |
| `tencentarc/gfpgan` | Лица, портреты | $0.002 |
| `philz1337x/clarity-upscaler` | Генеративный (дорисовывает) | $0.015 |

```bash
python3 -c "
import json, base64
with open('/tmp/source.jpg', 'rb') as f:
    img = base64.b64encode(f.read()).decode()
data = {'input': {'image': f'data:image/jpeg;base64,{img}', 'scale': 4}}
with open('/tmp/upscale-req.json', 'w') as f:
    json.dump(data, f)
"
RESPONSE=$(curl -s -X POST "https://api.replicate.com/v1/models/nightmareai/real-esrgan/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait" \
  -d @/tmp/upscale-req.json)
```

---

## 6. ImageMagick (локально, бесплатно)

```bash
# Resize
magick input.png -resize 1920x1080 output.png
# Точный размер с crop:
magick input.png -resize 1920x1080^ -gravity center -extent 1920x1080 output.png

# Конверт форматов
magick input.png output.webp
magick input.png -quality 85 output.jpg

# Compose (наложение PNG без фона на новый фон)
magick bg.jpg object-no-bg.png -gravity center -composite result.png

# Градиентный фон
magick -size 1200x800 gradient:'#1e1b4b'-'#312e81' gradient-bg.png

# Тень
magick object.png \( +clone -background black -shadow 60x10+5+5 \) +swap -background none -layers merge with-shadow.png

# Crop
magick input.png -crop 500x500+100+50 cropped.png

# Batch
magick mogrify -resize 50% -format webp *.png
```

---

## 7. Типичные пайплайны

### Иконка без фона
`generate (image-gen) → remove bg (851-labs) → resize 512x512 (magick) → save PNG`

### Hero-фон
`generate → upscale 4x (real-esrgan) → resize 1920x1080 (magick) → convert webp`

### Product shot на градиенте
`generate → remove bg → create gradient bg (magick) → compose → save`

### Замена фона на фото
`remove bg → compose на новый фон (magick) → save`

### Замена части
`grounded SAM (маска) → inpaint (flux-fill-pro) → save`

---

## 8. Telegram

```bash
source ./.env   # путь к своему .env с ADMIN_BOT_TOKEN / ADMIN_CHAT_ID
# PNG с прозрачным фоном — отправлять как document (не photo!)
curl -s -X POST "https://api.telegram.org/bot${ADMIN_BOT_TOKEN}/sendDocument" \
  -F "chat_id=${ADMIN_CHAT_ID}" \
  -F "document=@/tmp/no-bg.png" \
  -F "caption=Remove BG: описание"
```

---

## Цены
| Операция | Цена |
|----------|------|
| Remove BG | $0.0005 |
| Segment (SAM) | $0.003 |
| Upscale 4x | $0.005 |
| Inpaint | $0.05 |
| Expand | $0.01 |
| ImageMagick | бесплатно |
| **Полный пайплайн** (gen+rembg+upscale+resize) | **~$0.009** |
