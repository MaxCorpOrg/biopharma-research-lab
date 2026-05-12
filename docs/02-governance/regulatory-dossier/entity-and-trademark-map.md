# Entity And Trademark Map

## Scope

This file separates brand, seller, website-operator, and registry layers using only open sources captured in this repository.
It does not infer manufacturing or legal responsibility beyond the evidence currently on file.

## LipoLong / Soma Long Layer

Sources: `SRC-004`, `SRC-005`, `SRC-006`, `SRC-007`, `SRC-037`, `SRC-038`, `SRC-039`, `SRC-040`

Mapped open entities:

- `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"`
  - open company profile ties the entity to `ОГРН 1167746739621` and `ИНН 9710015505`
  - open company profile lists core activity `72.11` biotechnology research and development
  - open company profile lists `Хаджиев Тимерлан Абдулаевич` as general director and founder
  - `LIPOLONG` trademark is linked to the company
  - `SOMA LONG` trademark is linked to the company
- `lipolong.ru` commercial layer
  - contact page lists `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"` and `ИНН 9710015505`
  - offer page presents the company as seller for the internet shop
  - privacy page names `Хаджиев Тимерлан Абдулаевич` or the company as operator, so the privacy-layer operator wording is not cleanly separated
- `synbiotech.net` corporate layer
  - public contact page lists `ул. Тверская, д. 14/1, 1st Floor, Moscow, 125009`
  - public contact page lists `8-800-250-4000` and `info@synbiotech.net`
  - public about page describes antibodies, recombinant proteins, analytical methods, formulation work, liquid and freeze-dried dosage-form development, and stability studies

## Madcore Layer

Sources: `SRC-011`, `SRC-012`, `SRC-014`, `SRC-034`, `SRC-035`, `SRC-036`

Mapped open entities:

- `madcore.org` product and commerce layer
  - official product page presents `Madcore 2.0` as a cosmetic mezococktail with `5 mL` volume
  - official product page exposes declaration link `ЕАЭС N RU Д-RU.РА02.В.30619/24`
  - official product page and legal pages list `info@madcore.org`
- `ИП Магомедов Тимур Абдулгаджиевич`
  - public offer, privacy page, and advertising-consent page identify this IP as seller or operator
  - site pages list `ОГРНИП 325050000139584` and `ИНН 057301769690`
  - open RBC profile lists registration date `2025-08-13`, region `Республика Дагестан`, and internet-retail activity
- `MADCORE` trademark layer
  - open RBC trademark page ties the mark to `Султанов Гамид Владимирович`
  - current open evidence does not show the same person as the `madcore.org` seller/operator

## Continuity Signal

Sources: `SRC-008`, `SRC-009`, `SRC-011`, `SRC-013`

- `somalong.net` currently behaves as a transition layer pointing toward `Madcore`
- reseller pages create a continuity narrative between `Somalong` and `Madcore`
- this continuity is commercial and branding evidence only; it is not yet a full legal-chain proof

## Interpretation

The current open-record picture supports four separate layers:

- `ООО "СИНТЕТИК БИОТЕКНОЛОДЖИ"` is the strongest open legal anchor for `LIPOLONG` and `SOMA LONG`
- `Хаджиев Тимерлан Абдулаевич` is directly visible in the company and trademark correspondence layer, and also appears in the `lipolong.ru` privacy wording
- `ИП Магомедов Тимур Абдулгаджиевич` is the strongest open seller/operator anchor for `madcore.org`
- `MADCORE` trademark ownership currently sits on a different open-record layer from the site seller/operator

This does not disprove any product-line continuity, but it means `brand`, `seller`, `operator`, and `trademark owner` should remain separate fields in all downstream documentation until stronger documents connect them directly.
