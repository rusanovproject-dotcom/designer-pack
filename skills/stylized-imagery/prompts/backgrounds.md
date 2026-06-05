# Backgrounds — Скульптура + Неон

Фоновые текстуры и пейзажи для секций лендинга.
Назначение: подложка под текст, разделители секций, атмосферные фоны.
Формат: 1440x900px (16:10) или 1920x1080px (16:9).

---

## Архетип: Levitating Stone

Суть: монолит над водой = преодоление гравитации ограничений.

### Вариант A — Парящий камень (минимализм)
```
Large dark stone monolith levitating above perfectly still water, faint blue light crack running vertically through the stone #2563eb, soft reflection in water below, dense morning fog surrounding, no horizon visible, cold grey tones, minimal composition, one third rule, atmospheric and silent, photorealistic, 8k --ar 16:9 --v 6 --style raw --q 2
```

### Вариант B — Камень с синим свечением внутри
```
Ancient stone block floating in dark atmospheric space, internal blue glow visible through thin cracks #3b82f6, soft light spilling onto fog below, grey cold stone texture, deep void background #0c0c10, levitation with shadow beneath, minimal, cinematic, photorealistic, 8k --ar 16:10 --v 6 --style raw --q 2
```

### Вариант C — Каменные платформы (ступени)
```
Series of ancient stone platforms at different heights floating in dark void, connected by beams of electric blue light #2563eb, fog between levels, cold marble and granite textures, architectural composition, sense of ascent and progression, deep black background, photorealistic, 8k --ar 16:9 --v 6 --style raw --q 2
```

---

## Архетип: Mountains & Fog

Суть: природная монументальность как фон для смыслов.

### Вариант A — Горный пейзаж (универсальный фон)
```
Panoramic dark mountain landscape at twilight, dense fog in valleys between stone peaks, still dark lake reflecting faint blue glow #2563eb in the distance, cold grey and charcoal tones, no people, vast and silent, cinematic landscape photography, 8k --ar 16:9 --v 6 --style raw --q 2
```

### Вариант B — Абстрактный каменный фон (для текстовых секций)
```
Close-up dark stone rock texture with deep natural cracks, cold grey granite surface, faint blue light seeping through one major crack #3b82f6, subtle and minimal, dark atmospheric, used as website section background, photorealistic texture, 8k --ar 16:10 --v 6 --style raw --q 2
```

### Вариант C — Туман и вода (для нижних секций)
```
Still dark water surface at night with dense white fog hovering above, faint blue underwater glow visible #2563eb, minimal and atmospheric, dark sky merging with fog, no horizon, silence, photorealistic, wide shot --ar 16:9 --v 6 --style raw --q 2
```

---

## Архетип: Portal Gateway (как фон)

### Вариант A — Тёмный тоннель (фон для CTA-секции)
```
View through dark stone tunnel toward glowing blue light at end #2563eb, rough ancient rock walls on sides, small circle of blue sky visible at exit, dramatic perspective, photorealistic, cinematic, deep shadows, 8k --ar 16:9 --v 6 --style raw --q 2
```

---

## Рекомендации по использованию фонов

| Секция лендинга | Рекомендуемый вариант |
|----------------|----------------------|
| Hero | Portal A или Mountains A |
| Про платформу | Levitating Stone A |
| Тарифы | Levitating Stone B (как подложка карточек) |
| CTA | Portal A — Тоннель |
| Футер | Камень/туман — Mountains C |

**Важно для верстки:**
- Экспортировать с прозрачностью на краях (PNG) если нужен плавный переход
- Для тёмных секций: overlay `rgba(12,12,16,0.7)` поверх изображения
- Для текстовых секций: фон не должен конкурировать с текстом

---

## Негативный промт
```
--no people, figures, faces, text, bright colors, cyan, purple, orange, green,
cartoon, illustration, white background, sunny weather, clear blue sky daytime,
multiple neon lights, city lights, artificial structures (except stone/rock)
```
