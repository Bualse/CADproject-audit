# Adapter: IFC

## Вход
Файл `.ifc` (IFC2x3, IFC4, IFC4.3).

## Извлечение
1. `ifcopenshell` (Python) — парсинг сущностей.
2. Собрать: элементы (`IfcBuildingElement`), их `GlobalId`, `IfcType`, `PredefinedType`, свойства (`IfcPropertySet`), материалы, слои.
3. Пространственная структура: `IfcProject → IfcSite → IfcBuilding → IfcBuildingStorey → элементы`.
4. Коллизии: включить `Participate in Collision Detection` в ArchiCAD при экспорте, либо использовать `ifcopenshell` + пользовательские проверки пересечений.

## Что проверить
- Элементы без `GlobalId`/свойств.
- Элементы не в том `IfcBuildingStorey`.
- Проёмы: `IfcOpeningElement` ↔ `IfcDoor/IfcWindow` (см. `adapters/pdf.md`).
- Материалы: единый словарь.
- Атрибуты: заполнены обязательные PSet.

## Приоритет
Задел. Использовать, когда ArchiCAD/Revit экспортирует IFC.
