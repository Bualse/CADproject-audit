# Adapter: Revit (.rvt)

## Вход
Файл `.rvt`.

## Извлечение
1. Прямой парсинг `.rvt` — только через Revit API / pyRevit / Dynamo (Windows).
2. Альтернативы:
   - Экспорт в IFC → `adapters/ifc.md`.
   - Экспорт спецификаций (Schedule) в XLSX.
   - Экспорт листов в PDF → `adapters/pdf.md`.

## Приоритет
Задел. Использовать через IFC/PDF, пока не настроен Revit API.
