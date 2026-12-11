# Примеры (few-shot)

Здесь лежат обезличенные примеры «лист + спецификация» с ожидаемыми находками.
Формат: `NN_<тема>/input/` (PDF/JSON выгрузки), `NN_<тема>/expected/findings.json`.

## Рекомендуемые примеры для старта
1. `01_mention_without_spec` — на листе КР в примечании указан геотекстиль, в сводной ведомости его нет → `critical`.
2. `02_semantic_mismatch` — выноска «Каркас К-1», в спеке арматуры позиции К-1 нет → `critical`.
3. `03_ar_kr_gap` — балкон на плане АР, в КР узла опирания балкона нет → `critical`.
4. `04_crossref_broken` — ссылка «см. узел 5 на листе 11», на листе 11 узла 5 нет → `critical`.
5. `05_norm_obsolete` — ссылка на СП 20.13330.2011, актуальная редакция — .2016 → `warning`.
6. `06_completeness_missing` — 2-этажный дом, межэтажного перекрытия нет → `critical`.
7. `07_conditional_not_found` — дренажа и ливнёвки нет в проекте → `not_found` (info), не ошибка.
8. `08_dimension_missing` — на разрезе нет высотных отметок → `warning`.
9. `09_timber_trusses_no_fasteners` — на листе деревянная ферма, а в спеке крепежа только гвозди общего назначения без ГОСТ и нет зубчатых пластин → `critical` (semantic_mismatch).
10. `10_sandwich_panels_no_fire_class` — сэндвич-панели без указания класса по СП 2.13130 → `critical` (semantic_mismatch / norm_mismatch).
11. `11_ventilated_facade_no_fire_cutoffs` — НВФ без противопожарных отсечек по СП 2.13130 п. 5.2.3 → `critical` (completeness_missing / norm_mismatch).
12. `12_timber_no_antisepsis` — деревянные конструкции без антисептирования/антипиренов → `critical` (mention_without_spec).

## Как пополнять
- Кладите PDF (обезличенные) + эталонный `findings.json`.
- При следующем прогоне сверяйте выход с эталоном — это регресс-тест.
