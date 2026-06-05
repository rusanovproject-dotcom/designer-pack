---
name: image-gen
description: >
  Генерация изображений. Дефолтный движок настраивается под инфраструктуру автора
  (локальная/облачная модель). В комплекте — обёртки под Google Vertex (Nano Banana / Imagen)
  и OpenAI image (gpt-image-2), плюс Replicate для спец-операций.
  Use this skill when: нужна картинка, баннер, фон, иллюстрация, текстура, product shot, обложка.
  MANDATORY TRIGGERS: сгенерируй, картинка, изображение, фон, hero, баннер, иллюстрация, обложка, визуал.
---

# Генерация изображений

## 🔧 Движки — что и когда (читай первым)

В паке две готовые обёртки + Replicate. **Какой движок дефолтный — решает автор** (через `overrides.md` или ключи в `.env`). Скрипты не содержат секретов: все ключи и проекты берутся из env.

| Движок | Когда | Как вызвать |
|--------|-------|-------------|
| **Google Vertex** (Nano Banana / Imagen) | если у автора настроен GCP-проект + `gcloud auth` | `VERTEX_PROJECT=<проект> python3 skills/image-gen/scripts/generate-vertex.py --engine gemini -p "..." -o /tmp/gen.png -a 16:9` |
| **OpenAI image** (`gpt-image-2`) | по явному «через GPT / ChatGPT» (или как дефолт, если Vertex не настроен) | `OPENAI_API_KEY=<ключ> python3 skills/image-gen/scripts/generate-gpt.py -p "..." -o /tmp/gen-gpt.png -a 16:9` (по умолчанию OpenAI напрямую; для прокси — `OPENAI_BASE_URL=https://aihubmix.com/v1`) |
| **Replicate** | спец-операции (flux / img2img / upscale), по явной просьбе | см. низ файла |

**Логика по умолчанию:** не назвали движок → бери дефолт автора (см. `overrides.md`). «Через GPT» → OpenAI image. «Через Replicate» / нужен img2img/upscale → Replicate.

> ⚙️ **Настройка инфраструктуры** — задаётся один раз в `overrides.md` («дефолт — Vertex, проект X» / «дефолт — OpenAI, ключ в .env как Y»). Ключи живут в `.env` / env-переменных, НЕ в коде.
> Текст на картинке кривой у любого движка → генерируй ФОН, текст накладывай в коде/обработке.

## ⚙️ Перед генерацией

1. **Определи стиль** по `knowledge/styles.md`. Вшей палитру + язык стиля в промт.
2. **Напечатай полный промт в чат ДО запуска** (ловит ошибки в промте быстрее, чем в результате).
3. **ВСЕГДА 2 варианта** (вариации одной идеи) → отдай оба → автор выбирает.

## Промт (английский, конкретный)

Стиль/цвета/композиция/свет — из выбранного стиля (hex из `styles.md`). Фоны: "abstract, gradient, mesh, generative art". 3D-объекты: "glossy 3D sculpture, blue rim light glow, black background". Шаблоны — `knowledge/prompts.md`.

## Шаг 1 — Генерация (дефолтный движок автора)

**Vertex (Nano Banana):**
```bash
VERTEX_PROJECT=<проект> python3 skills/image-gen/scripts/generate-vertex.py --engine gemini \
  -p "ПРОМТ" -o /tmp/gen-v1.png -a 16:9
# авторизация — gcloud (auto-refresh)
```
Второй вариант — повтори с вариацией промта в `/tmp/gen-v2.png`.

**OpenAI image (по запросу «через GPT»):**
```bash
OPENAI_API_KEY=<ключ> python3 skills/image-gen/scripts/generate-gpt.py -p "ПРОМТ" -o /tmp/gen-gpt.png -a 16:9
# размеры 1:1 / 16:9 / 9:16
```

## Шаг 2 — Отдача результата (по среде)

- **В боте (Telegram):** отправь оба варианта через bot-API/MCP (см. инфру автора).
- **Локально/в проекте:** сохрани файл, приложи путь.
- Рядом — промт текстом и какой стиль использован.

## Aspect Ratios

`1:1` карточки/аватары · `16:9` hero/баннеры/обложки · `9:16` stories · `4:3` блог-превью · `3:2` фото-стиль.

## Удачные промты → в память

Промт, давший отличный результат → карточка в `memory.md` секция «Prompt Wins» (стиль, задача, полный промт, движок+параметры). Компаундит качество.

## A/B-лаборатория промтов

`scripts/prompt-lab.sh "base prompt" "var1" "var2" "var3" "var4"` — генерит 4 вариации одного промта. Для отправки превью в Telegram задай `TG_ENV` (путь к `.env` с `ADMIN_BOT_TOKEN`/`ADMIN_CHAT_ID`).

---

## Replicate — спец-операции (по явной просьбе)

> По умолчанию НЕ использовать. Подключать когда автор прямо просит Replicate, либо для операций, которых нет в основном движке (img2img-стилизация по референсу, flux, апскейл Real-ESRGAN). Требует `REPLICATE_API_TOKEN` в env.

```bash
# generate (flux-schnell)
curl -s -X POST "https://api.replicate.com/v1/models/black-forest-labs/flux-schnell/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" -H "Content-Type: application/json" \
  -H "Prefer: wait" -d '{"input":{"prompt":"ПРОМТ","aspect_ratio":"16:9","output_format":"jpg","output_quality":95}}'
```
```bash
# upscale 4x (Real-ESRGAN) — для hero
python3 -c "
import json, base64
with open('/tmp/gen-v1.png','rb') as f: img=base64.b64encode(f.read()).decode()
json.dump({'input':{'image':f'data:image/png;base64,{img}','scale':4}}, open('/tmp/up.json','w'))
"
curl -s -X POST "https://api.replicate.com/v1/models/nightmareai/real-esrgan/predictions" \
  -H "Authorization: Bearer $REPLICATE_API_TOKEN" -H "Content-Type: application/json" \
  -H "Prefer: wait" -d @/tmp/up.json
```

## Ограничения

- Выход Nano Banana/GPT ~1 МП — для печатных hero нужен апскейл (Replicate Real-ESRGAN, по запросу).
- Идентичность лица модели НЕ держат — для «сделай меня в стиле X» нужна face-preserving модель (отдельный под-режим).
