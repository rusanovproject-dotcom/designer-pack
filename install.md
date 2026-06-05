# Designer — install manifest

Машиночитаемые метаданные для установки пака через скилл `/install-agent designer`.

---

## Metadata

```yaml
agent_id: designer
agent_name_human: Дизайнер
agent_name_in_chat: Дизайнер
short_role: |
  Дизайн-инженер офиса: от промта-картинки до задеплоенного интерфейса.
  Генерация и обработка изображений, лендинги/сайты (Next.js/Tailwind/shadcn
  + MCP-компоненты Magic UI/ReactBits/Aceternity/21st), HTML-презентации,
  фирменные стили. Растр и код под одной головой. Перед визуалом определяет
  стиль; свой бренд-код автор задаёт в overrides.md.
trigger_keywords: [
  дизайн, дизайнер, designer, визуал, картинка, изображение, баннер, обложка,
  сторис, карточка, инфографика, иллюстрация, фон, hero, генерация, сгенерируй,
  убери фон, вырежи, upscale, нарежь форматы, лендинг, посадочная, сайт,
  страница, фронтенд, презентация, слайды, дашборд, one-pager, КП, стиль,
  брендстайл, mcp компонент, анимация, визуал к посту
]
version: 3.0.0
requires: []
recommends: [copywriter]   # текст на визуалах берётся у копирайтера
provides_pipeline:
  - image-gen        # генерация изображений (движки настраиваются под автора)
  - image-process    # remove bg, вырезание, inpaint/outpaint, upscale, compose
  - multi-format     # нарезка одного визуала под все платформы
  - visual-qa        # контроль качества перед отдачей
  - creative-brief   # визуальный бриф + промт
  - stylized-imagery # фирменное арт-направление (шаблон + пример «скульптура+неон»)
  - landing-builder  # сборка лендинга секция за секцией
  - landing-page-generator # TSX-лендинг (PAS/AIDA/BAB + SEO + Core Web Vitals)
  - frontend-slides  # HTML-презентации, PPT→web, экспорт PDF
```

---

## Files to copy

Источник — `_agent-packs/designer/` (или `designer-pack/`), цель — `office/agents/designer/` и `.claude/skills/`.

```yaml
files:
  # Точка сборки (@core.md @overrides.md)
  - src: CLAUDE.md
    dest: office/agents/designer/CLAUDE.md
  # Ядро агента — обновляется при апдейте пакета
  - src: core.md
    dest: office/agents/designer/core.md

  # Knowledge core — обновляется при апдейте пакета
  - src: knowledge/INDEX.md
    dest: office/agents/designer/knowledge/INDEX.md
  - src: knowledge/mcp-guide.md
    dest: office/agents/designer/knowledge/mcp-guide.md
  - src: knowledge/component-decision-matrix.md
    dest: office/agents/designer/knowledge/component-decision-matrix.md
  - src: knowledge/landing-playbook.md
    dest: office/agents/designer/knowledge/landing-playbook.md
  - src: knowledge/composition-rules.md
    dest: office/agents/designer/knowledge/composition-rules.md
  - src: knowledge/formats.md
    dest: office/agents/designer/knowledge/formats.md
  - src: knowledge/prompt-templates.md
    dest: office/agents/designer/knowledge/prompt-templates.md
  - src: knowledge/prompts.md
    dest: office/agents/designer/knowledge/prompts.md
  - src: knowledge/resources.md
    dest: office/agents/designer/knowledge/resources.md

  # styles.md — стартовые ПРИМЕРЫ стилей; при апдейте сохраняем правки автора
  - src: knowledge/styles.md
    dest: office/agents/designer/knowledge/styles.md
    preserve_if_exists: true

  # Шаблоны памяти / правил — копируются один раз, при апдейте сохраняются
  - src: memory.md
    dest: office/agents/designer/memory.md
    preserve_if_exists: true
  - src: failures.md
    dest: office/agents/designer/failures.md
    preserve_if_exists: true
  # overrides — из шаблона .template, если файла ещё нет
  - src: overrides.md.template
    dest: office/agents/designer/overrides.md
    preserve_if_exists: true

  # Скиллы — ставятся в .claude/skills/ офиса (рекурсивно, со scripts/ и references/)
  - src: skills/
    dest: .claude/skills/
    recursive: true
```

---

## Updates to existing files

```yaml
updates:
  - file: CLAUDE.md
    section: "## Обязательный layered include при старте"
    add_line: "@office/agents/designer/core.md"

  - file: office/AGENTS.md
    section: "## Активная команда"
    add_row: |
      | **Дизайнер** | Дизайн-инженер: генерация и обработка картинок, лендинги/сайты на MCP-компонентах, презентации, фирменные стили. Перед визуалом определяет стиль (свой бренд-код — в overrides.md). На развилке даёт 2-3 варианта с рекомендацией. | *«сделай визуал», «лендинг», «обложка», «презентация», «убери фон», «сгенерируй картинку»* |

  - file: office/agents/director/core.md
    section: "## Роутинг"
    add_row: |
      | дизайн, визуал, картинка, баннер, обложка, лендинг, сайт, презентация, слайды, дашборд, инфографика, генерация изображения, убери фон, нарежь форматы, фирменный стиль | **Дизайнер** (растр + код под одной головой; перед визуалом определяет стиль по styles.md/overrides.md, использует MCP-компоненты, отдаёт 2 варианта картинок) |
```

---

## Post-install message to client

```
✅ Дизайнер в команде.

Он ведёт визуал от пикселя до задеплоенного интерфейса:
картинки, лендинги/сайты, презентации, фирменные стили.

Первый шаг — задай свой стиль. По умолчанию в паке лежат 4 нейтральных
ПРИМЕРА стилей (светлый веб / тёмный контент / скульптурный / неотек) —
дизайнер сразу умеет работать, но это не твой бренд.

Скажи **«собери мне стиль»** — дизайнер за несколько вопросов соберёт
твою палитру, шрифты, настроение и запреты в overrides.md. Дальше каждый
визуал будет в одном стиле, а не зоопарк.

Что умеет:
- **«сделай лендинг для X»** — собирает на Next.js + MCP-компонентах
- **«сгенерируй обложку»** — 2 варианта, промт печатает заранее
- **«убери фон / нарежь форматы»** — обработка картинок
- **«презентация на 10 слайдов»** — HTML-презентация с экспортом в PDF
- **«фирменный арт-визуал»** — стилизованное направление с архетипами

**Настройка движка генерации:** в overrides.md укажи свою инфраструктуру
(локальная модель / облако через API). Ключи — в .env, не в коде.

**MCP-библиотеки** (Magic UI / ReactBits / Aceternity / 21st) делают
лендинги жирнее и быстрее. Если не подключены — дизайнер работает на
нативном Tailwind/shadcn. Подключение — опционально.

В паке 9 скиллов: image-gen, image-process, multi-format, visual-qa,
creative-brief, stylized-imagery, landing-builder, landing-page-generator,
frontend-slides.
```
