# Open Price Scan For Analytical Labs

Date: `2026-04-27`

## Scope

This note checks open pricing for peptide-relevant analytical services and separates:

- official disclosed price
- official capability without price
- working interpretation about fitness for the `LipoLong` vs `PDBSN` question
- unresolved gaps

The target question is not generic peptide QC. The target question is external `RUO` analytical comparison of a commercial `LipoLong` sample against a `PDBSN` reference, ideally with targeted `LC-MS/MS` and chromatographic comparison.

## What is known

### 1. Current core shortlist labs have official capability pages but no open price

`ChemPartner` officially lists biologics analytical capabilities including sequence confirmation, peptide mapping, and `LC-MS/MS`, but no public price was found on the official service page.

Source:

- `SRC-044` https://www.chempartner.com/services/translational-biology/biochemistry/biologics-analytical-services

`Medicilon` officially lists analytical chemistry capabilities including `LC-MS`, `LC-MS/MS`, `HPLC`, impurity analysis, and structure confirmation, but no public price was found on the official service page.

Source:

- `SRC-046` https://medicilon.com/chemistry/analytical-chemistry-services/

Implication:

- we cannot honestly call either `ChemPartner` or `Medicilon` "the cheapest" from open evidence alone
- they still remain the best current fit for the actual project scope

### 2. Open web pricing exists for smaller peptide-analysis labs and academic core facilities

`Novatia` publishes peptide/protein MS prices on its official page:

- peptide MW confirmation: `$100`
- peptide HRMS: `$150`
- peptide `LCMS_P`: `$275`
- peptide mapping: `$1500`

Source:

- `SRC-051` https://www.enovatia.com/peptide-and-protein-pricing/

`Blue Pep Lab` publishes menu pricing on its official quote page:

- `HPLC` purity analysis: `$149`
- `LC-MS`: `$199`
- full identity package: `$299`

Source:

- `SRC-049` https://www.bluepeplab.com/get-quote.php

`ZyntroTest` publishes menu pricing on its official services page:

- peptide purity analysis: `$200/sample`
- biotech and custom analytical support: `$350+`

Source:

- `SRC-050` https://zyntrotest.com/services.html

`Cornell University` publishes external pricing for targeted peptide quantitation:

- `MRM-LC-MS/MS` peptide quantitation, 30 min gradient: `$196.80` per sample for external users
- `MRM-LC-MS/MS` peptide quantitation, `>=60 min` gradient: `$328` per sample for external users
- method development and interpretation are priced separately

Source:

- `SRC-052` https://www.biotech.cornell.edu/core-facilities-brc/services/targeted-peptide-small-molecule-quantitation

`Bio-Synthesis` publishes peptide/protein MS pricing:

- electrospray MS: `$300`
- `ESI-MS/MS`: `$350`
- `LC-MS`: `$350`
- `LC-MS/MS`: `$600`
- `RP-HPLC`: `$250`

Source:

- `SRC-053` https://www.biosyn.com/Mass-Spectrometry-Analysis.aspx

## What is only claimed or only partially comparable

The lowest open prices are not automatically the best match to the project question.

Examples:

- `Novatia` `$100` is only MW confirmation, not a full matrix comparison of `LipoLong` against a peptide reference
- `Blue Pep Lab` and `ZyntroTest` show transparent menu pricing, but the posted services look closer to peptide QC / identity confirmation than to a fully specified comparator workflow in a hyaluronate-containing commercial matrix
- `Cornell` has a strong method match for targeted peptide quantitation, but academic core pricing may still require separate setup, method development, and coordination steps

## What remains unknown

We still do not have open public price evidence for the two most relevant shortlist labs:

- `ChemPartner`
- `Medicilon`

We also do not have an apples-to-apples public quote for this exact scope:

- commercial `LipoLong` sample intake
- comparator `PDBSN` reference intake
- targeted `LC-MS/MS` for `PDBSN`
- targeted `LC-MS/MS` for `Met(O)-PDBSN`
- `HPLC/UPLC` profile comparison
- written report with chromatograms and `MS/MS` evidence

## Working conclusion

### Cheapest by openly posted list price

The cheapest official price found in this scan is `Novatia` at `$100` for peptide MW confirmation.

This is a real official posted number, but it is not the same thing as the full analytical comparison needed for `LipoLong` vs `PDBSN`.

### Cheapest more relevant commercial menu option

Among commercial peptide-testing pages with openly posted menu prices that are closer to identity and purity work, `Blue Pep Lab` is the cheapest visible option in this scan:

- `$149` for `HPLC` purity
- `$199` for `LC-MS`
- `$299` for a full identity package

This is still not proof that it will be the cheapest for the exact custom `LipoLong` comparator scope.

### Best evidence-based next action

For the actual project question, the best uncertainty-reducing step is:

1. send the same `RUO` analytical RFQ to `ChemPartner` and `Medicilon`
2. use `Blue Pep Lab`, `ZyntroTest`, `Novatia`, `Cornell`, and `Bio-Synthesis` as open benchmark anchors
3. compare the first real scope-matched quotes, not generic menu prices

## Bottom line

- If the question is "what is the cheapest openly posted lab price I found," the answer is `Novatia` at `$100`
- If the question is "what is the cheapest openly posted commercial peptide-testing option closer to our use case," the answer is `Blue Pep Lab`
- If the question is "which current shortlist lab is cheapest for the real `LipoLong` comparison task," that remains `not confirmed` until we receive RFQs from `ChemPartner` and `Medicilon`
