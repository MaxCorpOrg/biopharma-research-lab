# Legal And Regulatory Master File

## Purpose

This master file consolidates the open legal, brand, seller, operator, and registry picture for:

- `LipoLong`
- `Soma Long / Somalong`
- `Madcore`
- related company and IP layers currently visible in open sources

It is designed to be the single downstream reference for outreach, evidence review, and future document capture.

## Evidence Rules

- `captured`: directly visible in an open page captured during this pass
- `claim captured`: visible only on a reseller or other weaker page
- `link captured`: a primary page exposes a link or identifier, but the linked official card is not archived yet
- `anomalous`: wording is inconsistent or mixes multiple legal actors

## Executive Summary

### Strongest Open Anchors

- `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"` is the strongest open legal and trademark anchor for `LIPOLONG` and `SOMA LONG`
- `Хаджиев Тимерлан Абдулаевич` appears in the company layer, trademark correspondence layer, and `lipolong.ru` privacy wording
- `ИП Магомедов Тимур Абдулгаджиевич` is the strongest open seller/operator anchor for `madcore.org`
- `MADCORE` trademark ownership is currently visible on a separate open-record layer from the `madcore.org` seller/operator layer

### Main Open Gaps

- the official `pub.fsa.gov.ru` card for `ЕАЭС N RU Д-RU.РА02.В.30619/24` could not be archived from the current environment
- `Somalong` still lacks a directly captured official declaration or a fuller official legal page set
- `ТУ` references for `Somalong` and `Madcore` remain weak until stronger documents are captured
- `lipolong.ru/privacy` uses mixed operator wording and should not be treated as a clean single-party identity statement

## Consolidated Fact Table

| Layer | Subject | Open Fact | Status | Main Sources |
| --- | --- | --- | --- | --- |
| Company | Synthetic Biotechnology | `ОГРН 1167746739621`, `ИНН 9710015505`, active company, primary activity `72.11` biotechnology R&D | captured | `SRC-005` |
| Person | Khadzhiev T.A. | listed as general director and founder of `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"` | captured | `SRC-005` |
| Trademark | LIPOLONG | owner is `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"`, reg. date `2023-12-05` | captured | `SRC-006` |
| Trademark | SOMA LONG | owner is `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"`, reg. date `2023-12-05` | captured | `SRC-007` |
| Seller page | lipolong.ru | offer page identifies `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"` as seller | captured | `SRC-037` |
| Contact page | lipolong.ru | contact page lists company, `ИНН 9710015505`, phones, and store email | captured | `SRC-004` |
| Privacy page | lipolong.ru | operator wording names `Хаджиев Тимерлан Абдулаевич` or the company | anomalous | `SRC-038` |
| Corporate page | synbiotech.net | public contact and about pages describe biotech capabilities, analytical methods, formulation, and stability work | captured | `SRC-039`, `SRC-040` |
| Product page | Madcore | official page shows `5 mL` cosmetic product and declaration link `ЕАЭС N RU Д-RU.РА02.В.30619/24` | link captured | `SRC-011` |
| Seller | Madcore | public offer identifies `ИП Магомедов Тимур Абдулгаджиевич` as seller | captured | `SRC-034` |
| Operator | Madcore | privacy and advertising pages identify the same IP as operator | captured | `SRC-012`, `SRC-035` |
| Person registry | Magomedov T.A. | open RBC page lists `ИНН 057301769690`, `ОГРНИП 325050000139584`, registration `2025-08-13`, Dagestan, internet-retail activity | captured | `SRC-036` |
| Trademark | MADCORE | open trademark page links the mark to `Султанов Гамид Владимирович` | captured | `SRC-014` |
| Transition | Somalong | `somalong.net` indicates continuity toward `Madcore` but does not close the legal chain | captured | `SRC-008` |
| TU claim | Somalong | `ТУ 20.42.15-004-03842604-2022` appears on reseller page | claim captured | `SRC-009` |
| TU claim | Madcore | `ТУ 20.42.15-001-42907932-2023` appears on reseller page | claim captured | `SRC-013` |

## Product-Specific Notes

### LipoLong

- the brand, seller, and trademark layers align more tightly than they do for `Madcore`
- the strongest open legal chain is:
  - company registry
  - trademark registry
  - contact page
  - offer page
- the main unresolved issue is privacy-page operator wording

### Soma Long / Somalong

- the strongest open legal anchor remains the `SOMA LONG` trademark under `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"`
- the current `somalong.net` capture is more of a transition signal than a full legal dossier
- current `Somalong` composition and `ТУ` references still rely on weaker commercial pages

### Madcore

- the official site is internally consistent around the `ИП Магомедов Тимур Абдулгаджиевич` seller/operator layer
- the trademark owner layer does not currently match the seller/operator layer
- the declaration number is visible on the official site, but the official declaration card itself is not yet archived here

## Operational Rules For Downstream Documents

- always keep `brand`, `site seller`, `site operator`, `trademark owner`, and `registry entity` in separate fields
- mark `ТУ` references from reseller pages as `unconfirmed` until replaced by stronger documents
- treat the `Madcore` declaration as `identifier captured, card pending`
- treat the `lipolong.ru` privacy operator wording as `mixed / requires clarification`

## Immediate Next Actions

1. Retry capture of the official `pub.fsa.gov.ru` declaration card for `Madcore`.
2. Continue searching for directly captured `Somalong` legal pages or archived declaration cards.
3. Resolve whether `lipolong.ru/privacy` reflects a real dual-operator arrangement or a site-template artifact.
4. Keep all outreach documents aligned to this file so the legal chain is not silently collapsed.
