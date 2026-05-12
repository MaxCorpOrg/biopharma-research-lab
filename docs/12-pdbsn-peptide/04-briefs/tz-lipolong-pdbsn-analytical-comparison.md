# Техническое Задание На Анализ LipoLong Против PDBSN

## Цель

Определить, содержит ли запечатанный коммерческий `LipoLong` пептид `PDBSN` или близкий окисленный вариант.

## Какие образцы планируются

1. оригинальный запечатанный `LipoLong`
2. `PDBSN` как `RUO`-референс
3. при наличии `Met(O)-PDBSN`
4. при наличии scrambled `PDBSN`

## Главные вопросы к лаборатории

1. Выявляется ли `PDBSN` в коммерческом образце?
2. Выявляется ли окисленная форма `Met(O)-PDBSN`?
3. Если `PDBSN` не подтверждается, есть ли в образце другой пептидоподобный актив?

## Требуемый пакет анализов

### A. Целевое подтверждение

- targeted `LC-MS/MS` на `PDBSN`
- targeted `LC-MS/MS` на `Met(O)-PDBSN`
- сравнить:
  - точную массу
  - retention time
  - `MS/MS`-фрагменты
  - поведение пика против референса

### B. Расширенный follow-up

- untargeted peptide fingerprint
- описать основные peptide-related peaks
- указать, выглядит ли образец:
  - peptide-free
  - peptide-rich
  - ambiguous

### C. Характеристика матрицы

- `HPLC/UPLC` профиль
- наличие гиалуроновой кислоты
- проверка `NaCl` и цитрата, если возможно
- `pH`
- osmolality
- viscosity или rheology, если доступно

### D. Exclusion-screen

- sodium deoxycholate или deoxycholate-like сигнал
- phosphatidylcholine или phospholipid-like сигнал, если возможно

## Важная пометка по образцу

Лаборатория должна рассматривать `LipoLong` как:

- `HA-rich peptide matrix`

Пробоподготовку и извлечение нужно валидировать именно под такую вязкую матрицу.

## Какой отчёт нужен на выходе

- короткий письменный отчёт
- хроматограммы
- `MS/MS`-спектры для целевых находок
- итоговое заключение в одном из трёх вариантов:
  - confirmed
  - not confirmed
  - inconclusive

Если результат `inconclusive`, лаборатория должна прямо написать почему.

## Граница проекта

Этот запрос нужно описывать только как:

- commercial sample characterization
- `RUO`
- non-clinical
- not for human-use development
