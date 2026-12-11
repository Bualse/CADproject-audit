# project-audit — универсальный скилл аудита проектной документации (v1.2)

Скилл для **Google Antigravity / Claude Code / Cursor / GPT Codex / Zcode GLM** и любых других агентских LLM.  
Инженерный аудитор строительной проектной документации (**АР, КР, КМ, КЖ, ИОС**) по СП/ГОСТ с генерацией структурированного отчёта в Word (`.docx`).

## Возможности
- проверка реквизитов и «принадлежности проекту»;
- согласованность «элемент ↔ документы» (включая деревянные фермы, сэндвич-панели, вентилируемый фасад);
- актуальность СП/ГОСТ и аудит технических несоответствий;
- выявление «забытых» элементов (этажность ↔ перекрытия, фундамент ↔ стены и т.п.);
- кросс-проверка разделов **АР ↔ КР**;
- кросс-листовые ссылки (карта «дыр»);
- полнота размеров, выносок, марок и качества оформления листов;
- условные проверки (дренаж, ливнёвка, лестницы, проёмы, трубы, ИОС, вентиляция, дымоходы, пандусы, ограждения кровли, молниезащита, слуховые окна, НВФ, сэндвич-панели).

Отчёт: **Word (`.docx`)** — кратко, чётко, по порядку листов. PDF и JSON — опционально.

---

## Установка

Выберите удобный способ: **одной командой в терминале** или **готовым промптом для вашей LLM**.

### Вариант 1: Одной командой в терминале

#### Универсально через `npx` (Claude Code, Cursor, Antigravity и др.)
```bash
npx skills add Bualse/CADproject-audit
```
После установки скилла доустановите Python-зависимости (нужны для чтения PDF и сборки отчёта в Word):
```bash
pip install python-docx pyyaml jsonschema pdfplumber pymupdf
```

#### Google Antigravity (глобально через `git` + изолированный `.venv`)
```bash
git clone https://github.com/Bualse/CADproject-audit.git ~/.gemini/config/skills/project-audit && python3 -m venv ~/.gemini/config/skills/project-audit/.venv && ~/.gemini/config/skills/project-audit/.venv/bin/pip install -r ~/.gemini/config/skills/project-audit/requirements.txt
```

#### Claude Code (в текущий проект)
```bash
git clone https://github.com/Bualse/CADproject-audit.git .claude/skills/project-audit && python3 -m venv .claude/skills/project-audit/.venv && .claude/skills/project-audit/.venv/bin/pip install -r .claude/skills/project-audit/requirements.txt
```

#### Cursor (в текущий проект)
```bash
git clone https://github.com/Bualse/CADproject-audit.git .cursor/rules/project-audit && python3 -m venv .cursor/rules/project-audit/.venv && .cursor/rules/project-audit/.venv/bin/pip install -r .cursor/rules/project-audit/requirements.txt
```

---

### Вариант 2: Готовым промптом для любой LLM

Скопируйте и отправьте вашему AI-агенту (Antigravity, Claude Code, Cursor, Codex и др.):

```text
Установи мне навык аудита строительной проектной документации project-audit (v1.2) из репозитория https://github.com/Bualse/CADproject-audit.git:
1. Клонируй репозиторий в глобальную папку навыков твоей среды (для Google Antigravity — ~/.gemini/config/skills/project-audit, для Claude Code — ~/.claude/skills/project-audit или .claude/skills/project-audit, для Cursor — .cursor/rules/project-audit).
2. Создай внутри папки навыка виртуальное окружение Python (.venv) и установи зависимости из requirements.txt.
3. Проверь, что файлы SKILL.md, rules.yaml и report/word_builder.py на месте, и подтверди готовность к работе.
```

---

## Подключение к другим средам

- **GPT Codex:** положите `SKILL.md` и `rules.yaml` (вместе с папками `prompts/`, `adapters/`, `report/`, `schema/`) в корень проекта.
- **Zcode GLM / ручной режим:** передайте содержимое `SKILL.md` и `rules.yaml` в system prompt.

## Быстрый старт

1. Откройте папку с чертежами/спецификациями (PDF, DWG, IFC, RVT, ArchiCAD).
2. Напишите агенту:
   > «Проверь проект по скиллу `project-audit`, на входе — PDF чертежи в этой папке».
3. Скилл проведёт аудит и сохранит готовый `report.docx` в папку проверяемого проекта.

## Структура репозитория

```text
CADproject-audit/
├── SKILL.md            # Главная инструкция навыка (v1.2)
├── rules.yaml          # Машиночитаемые правила и нормы СП/ГОСТ
├── requirements.txt    # Зависимости Python для чтения PDF и сборки Word
├── adapters/           # Адаптеры форматов (PDF, DWG, IFC, RVT, ArchiCAD)
├── prompts/            # Детальные чек-листы проверок по уровням
├── report/             # Генератор отчёта Word (word_builder.py)
├── schema/             # JSON-схема результатов аудита (report.schema.json)
└── examples/           # Примеры использования
```
