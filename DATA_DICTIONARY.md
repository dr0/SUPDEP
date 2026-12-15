# Data dictionary

This file lists the data files of this repository, each with its sha256 and size, and with its number of records and its fields where it has them. Remaining value is in pounds on 31 July 2025. A key `batch:row` (or the fields `batch` and `row`) identifies one supplier contract of the stock. In `dataset/buyer_name_fixes.csv` and under `validation/`, such a key can also identify a record that left the stock.

Unless stated otherwise for a file, the readers and blind readers named here are language-model readers (Claude Opus 5.5; Section 4.4 of the paper).

MASKING_POLICY.md lists the withheld fields. The data are under CC BY 4.0, with the source credits in LICENSE.


## Codes of samples, awards and check items

In the validation files, each sample, award and check item has a short code. The possible copy pair is the exception, and is identified by its two records. The code families are:

| code | files | meaning |
| --- | --- | --- |
| `A01` to `A45` | `validation/two_readers/values_1bn_*` | an award of the two-reader check of published values above £1bn (rule 18) |
| `N01` to `N58` | `validation/two_readers/values_250m_*` | an award of the two-reader check of awards of £250m or more (rule 18) |
| `Q01` to `Q19` | `validation/two_readers/largest_awards_again*` | an award of the second two-reader check of the largest awards (rule 18) |
| `R01` to `R04` | `validation/two_readers/calloffs_250m_*` | a call-off of £250m or more judged by two readers (rule 18); in `values_250m_contract_rows.csv`, R codes identify the supplier contracts of the £250m check |
| `H01`, `K01`, `A001`, `B001`, `C001` and on | `validation/samples/blind_sample_sheet_1.csv` to `_5.csv` | a sample of a blind sample sheet: H sheet 1, K sheet 2, A sheet 3, B sheet 4, C sheet 5. In the £1bn check and the check of call-offs by procurement method, the items have their own C codes, which identify other awards |
| `F01` to `F30` | `validation/samples/framework_notices_*` | an item of the framework notices sample (rule 6); the items of the transparency and start check are named `start_` or `concluded_` and a number |
| `G01`, `value_01`, `T01`, `C01`, `I01`, `S01` and on | `validation/two_readers/value_and_copy_checks_*` | an item of the value and copy check: G an award, value_ a single record's value, T a single record, C and I a pair of records, S01 and S02 a pair of records and S03 a single award |
| `L01`, `N01`, `P01`, `S01` and on | `validation/two_readers/copy_ends_*`, `values_1bn_again_*` | an item of the copy-end check or of the second £1bn check: N a single record, L, P and S a pair of records |
| `G` and six digits | every file with a group field except `dataset/footprint_groups.csv` and `validation/ownership/list_status_outcomes.csv` | a supplier group outside Table E.1, by a neutral code; the groups of Table E.1 and `unattributed` keep their names |
| `M01` to `M14` | `validation/ownership/list_status_outcomes.csv` | a group of the list-status check |
| `S001` to `S019` | `validation/two_readers/largest_awards_again_contract_rows.csv` (`sample_id`) | a contract of the second check of the largest awards |
| `C001` to `C080` | `validation/samples/calloffs_by_method_rule18_outcomes.csv` | an award of the two-reader check of call-offs by procurement method (rule 18) |
| `Z001` and on | `validation/samples/framework_places_rule18_outcomes.csv` | an award of the two-reader check of single-supplier awards given no value as framework places (rule 18) |
| `start_001`, `concluded_001` and on | `validation/two_readers/transparency_and_start_outcomes.csv` | an item of the transparency and start check: `start` a notice's start date, `concluded` whether the notice records a concluded contract |

## `code/fetch/retrieval_manifest.csv`

The retrieval manifest. It gives the address, retrieval time, size and sha256 of the files with content downloaded from the procurement portals and the other sources named under `source`. The exceptions are stated below. The HTTP status is given where logged. A file with content is an answer with HTTP status 200 that is not empty, or a bulk file. Some downloads whose bytes equal those of a listed file are not listed. Answers with another status or with no content are not listed, nor is one robots file whose address was not recorded. Files dated after 7 November 2026 are of two kinds. Some were fetched for later checks and corrections. The others are weekly captures of portal pages, taken from 9 November to 7 December 2026. A script for rule 9 used the captures of 9 November and an earlier capture of 3 November. Companies House records, the exchange rates, the Gazette file and the strategic supplier lists are not in it. Where `content_sha256` is filled, it is the sha256 of the content without the request-time stamp. For 12 files the address lacks the query that was sent: 7 Contracts Finder `search_notices/json` answers and 5 Sell2Wales search pages. The manifest alone is not enough to repeat these requests.

sha256 `6c7306b514080e50c24bd483e32a4a16789e1dcd37997cc1f955d074bffa9513`, 4,213,583 bytes, 11,962 records

| column | meaning |
| --- | --- |
| `source` | portal or source of the file (cf, fts, pcs, sell2wales, ted: API or notice pages; cf_ocp_registry, fts_ocp_registry: the OCP Data Registry's yearly files; ted_bulk_can, ted_bulk_cn: TED bulk files; etendersni: eTendersNI's robots file and its search form, which needs a captcha, so no notice was downloaded) |
| `kind` | `api_page` (9,876 rows): a page of a portal's API answer; `notice_page` (2,014): a notice's page or download; `bulk_archive` (38): a bulk file; `registry_file` (12): a web page of Sell2Wales or Public Contracts Scotland, or a file of the Open Contracting Partnership's Data Registry; `connection test` (22): a request made to test a service before the downloads |
| `url` | the address the file was downloaded from |
| `method` | HTTP method of the download (GET, or POST for the two Sell2Wales download-form submissions) |
| `post_form` | for a POST download: the form fields the study's download posted, with the form page's address and the month's last day as placeholders. The hidden fields were taken from the form page at request time and not logged. Empty otherwise |
| `retrieved_utc` | time of the download (UTC; for files whose download time was not logged, the local copy's file time, see note) |
| `http_status` | HTTP status of the download (200; empty for files whose download was not logged) |
| `bytes` | size of the downloaded file in bytes |
| `sha256` | sha256 of the downloaded bytes |
| `content_sha256` | for a JSON API response kept by us: sha256 of its canonical JSON without the request-time stamp 'publishedDate'; empty otherwise. For a later download of an unchanged response, this field matches and `sha256` differs |
| `file` | the name the file was stored under (the fetch writes it under this name) |
| `recorded_sha256_match` | for bulk archives whose sha256 a parse log recorded: whether it equals the local copy's (true/false); empty otherwise |
| `note` | the fetch tag, or a note on the row |

## `dataset/bridge_calloff_split.json`

The call-off line of the bridge split into call-off wording in the title and call-off by procurement method, as Table B.1 prints it.

sha256 `b1154c0718c32e4b586bdc9f652f5c0d512223a53eb67600a1884949538781a2`, 202 bytes

| field | type | meaning |
| --- | --- | --- |
| `(top)` | object | Table B.1's call-off line split into its title part and its procurement-method part |
| `line` | string | the id of the line that is split, as `lines[].id` in `bridge_steps.json` |
| `rows_touched` | integer | supplier contracts the line changes |
| `change` | number | the line's change in remaining value, in pounds |
| `method` | object | the line's supplier contracts that are call-offs by procurement method |
| `method.rows` | integer | supplier contracts of that part |
| `method.change` | number | their change in remaining value |
| `title` | object | the line's other supplier contracts: call-off wording in the title |
| `title.rows` | integer | supplier contracts of that part |
| `title.change` | number | their change in remaining value |

## `dataset/bridge_line_labels.json`

The paper's label for each bridge line that Table B.1 prints, as [line id, label].

sha256 `1fe0f735b2a53f066d821501572fed3a40b2391fd0f793bb6769699fa29e566e`, 13,683 bytes

| field | type | meaning |
| --- | --- | --- |
| `(top)` | array | one entry per line that Table B.1 prints, in its order; the call-off line stands whole in that order, and its two parts follow at the end |
| `[]` | array | one bridge line: [line id, label] |
| `[][]` | string | the line id as in `bridge_steps.json` (with `.title` or `.method` for a part of the call-off line), then the label Table B.1 prints in that row |

## `dataset/bridge_steps.json`

The bridge from the mechanical figure to the best estimate (Table B.1). It holds the mechanical and best totals, and one line per rule step with the supplier contracts it touched and its change in remaining value. Each line id starts with the rule of Appendix B.1 that the line applies.

sha256 `6e608ef85c90b784f05acc91e1eae25fb343712f6da3d7f3b3b5c4f40d94a49f`, 11,857 bytes

| field | type | meaning |
| --- | --- | --- |
| `(top)` | object | the bridge |
| `off` | object | the totals before the lines |
| `off.mech` | array | the rules applied mechanically: supplier contracts and remaining value |
| `off.best` | array | each award notice's own start, end and buyer taken in place of the compiled record: supplier contracts and remaining value |
| `on_best` | object | the best estimate |
| `on_best.rows` | integer | supplier contracts in force |
| `on_best.value` | number | remaining value |
| `lines` | array | one entry per bridge line, in the pipeline's order; a line with no supplier contract and no change is not printed; the line `rule18_later_judgment_no_value` is printed as part of `rule18_own_value` |
| `lines[]` | object | one line |
| `lines[].id` | string | the line id: `rule` and the number of the rule the line applies, then a short name |
| `lines[].rows_touched` | integer | supplier contracts the line changes |
| `lines[].change` | number | the line's change in remaining value, in pounds |

## `dataset/buyer_name_fixes.csv`

Buyer names fixed before the buyer type is set (rule 14): one record per supplier contract, with the buyer name that replaces the stock's. The file has 1,830 records. The code changes the buyer name of 1,787 supplier contracts of the stock. Of these, 1,776 are the replacements of rule 14 that Appendix B.1 of the paper counts. The other 11 are Gigabit awards whose buyer field named the supplier; they take Building Digital UK (rule 14). Of the other records, 1 is of a supplier contract under rule 14 that keeps its buyer name, and 42 are of supplier contracts that are not in the stock. The fields `ocid` and `old_buyer` are filled on 17 records. Before these fixes, a step of the pipeline set the buyer of some awards from the notice, such as the body an agent bought for. The stock's `buyer_name` holds the buyer that step set.

sha256 `5be62c0a1ed762794fc18f2cc993793bfe58d2ec4a55b09a60a233f0bf5ce369`, 94,009 bytes, 1,830 records

| column | meaning |
| --- | --- |
| `key` | supplier contract key: batch:row |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `old_buyer` | buyer name before the fix |
| `new_buyer` | buyer name after the fix |

## `dataset/buyer_agent_names.csv`

The name list of rule 14: portals, buying agents and shared services that buy for others. A buyer whose name matches a pattern counts as one, beside `flag_buyer_agent_portal` of the stock. Each pattern is a regular expression, matched without regard to case on the buyer name as published, before the fixes of `dataset/buyer_name_fixes.csv`.

sha256 `7c81dbbd6cd4a1585e56d0ba7e5155e06e6485e7b4e087480ebb9a5ffeccc32a`, 648 bytes, 27 records

| column | meaning |
| --- | --- |
| `pattern` | a regular expression that matches one body or service, or its other spellings |

## `dataset/buyer_types.parquet`

The buyer type of each notice and buyer of the stock (rule 14); notices outside the stock are left out. The field `new_type` is one of central, local, health, education and other, and `basis` records how it was set.

sha256 `1e8aca415ef2a978fb48e33180d177125e9bf2d2702fcbc25238c9b47dab6df9`, 3,107,146 bytes, 138,224 records

| column | meaning |
| --- | --- |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `buyer_name` | buyer as published; '[name withheld: possible person]' where it may name a person (`MASKING_POLICY.md`) |
| `new_type` | buyer type assigned (rule 14) |
| `basis` | how the buyer type was set. The basis is a rule set by the authors for listed bodies or kinds of body (`authors' rule:` followed by them), or a rule for a named body. It can also be a portal field, the list of central bodies, a word rule, an abbreviation or the default. Where another buyer is named under rule 14, it is the real buyer's type |
| `match` | how the notice's buyer was found in the portal record, one of 7 values: single buyer party; no portal record; buyer name matched; buyer party held, no type field; several buyer parties, no name match; all buyer parties give the same type; empty for the records of rule 14 |
| `has_field` | true where the portal gives a buyer-type field |

## `dataset/footprint_by_alternative.parquet`

Per supplier group and per alternative (30): the public bodies served without the bodies that buy for others, the buyer types and the value per year. All three are counted on supplier contracts with positive remaining value. The bodies are counted with and without the bodies that buy for others (Section 4.4 of the paper). The count without them is the smaller of the two.

sha256 `bafa9964a1a1050c0a5c9f22d4d59cdc0999b801e375eaec03be7403975fb59e`, 2,293,627 bytes, 2,270,352 records

| column | meaning |
| --- | --- |
| `group` | supplier group id (as group_id). Of the 80,376 groups, 4,235 hold no record of the stock: 4,224 exist only under the 75th-percentile default end, whose contracts are in force on 31 July 2025 only under that end, and 11 only under the upper grouping |
| `alternative` | the alternative: duplicate rule (`dedupe_none`, `dedupe_project`, `dedupe_strict_key`, `dedupe_loose_key`, `dedupe_independent`: the rule of the separate implementation), default end (`end_p50` the median length, `end_p25` and `end_p75` the 25th and 75th percentile lengths), grouping and PFI, joined by a bar |
| `bodies` | public bodies served (without the bodies that buy for others) |
| `buyer_types` | buyer types served |
| `value_per_year_gbp` | value per year in pounds |

## `dataset/footprint_groups.csv`

The supplier groups of Table E.1 (a cross-body footprint under all 30 alternatives), with their footprint figures and their list status. Two separate blind readers (Claude Opus 5.5) judged the list status of 71 of the 92 groups (Section 4.4 of the paper). The status of the other 21 listed groups comes from other judgments (Table B.2). Of these, 4 were judged by two other language-model readers, 14 by one model reader and 1 by another language-model reader where those readers could not judge. The other 2 were matched by list name and company number in code.

sha256 `52a61bfb92a8f07750f18bc1459a7ea36d26a9aede7c72aea32c8601dda4385a`, 10,912 bytes, 92 records

| column | meaning |
| --- | --- |
| `group` | supplier group id (as group_id) |
| `list_status` | the list status taken: on a list or on neither (its sources are given above), with the values of `final_status` in `validation/ownership/list_status_outcomes.csv`. On neither includes the groups for which both blind readers answered "cannot tell". |
| `list` | which strategic supplier list |
| `list_entry` | the entry on the list |
| `bodies_main` | bodies under the main alternative |
| `bodies_min` | fewest bodies over the alternatives |
| `bodies_max` | most bodies over the alternatives |
| `buyer_types_main` | buyer types under the main alternative |
| `buyer_types_min` | fewest buyer types over the alternatives |
| `value_per_year_main_gbp` | value per year under the main alternative, in pounds |
| `value_per_year_min_gbp` | lowest value per year over the alternatives |
| `value_per_year_max_gbp` | highest value per year over the alternatives |
| `alternatives_crossing` | alternatives in which the group has a footprint |
| `knife_edge` | true where the group is near a threshold (11 bodies or fewer or £55m a year or less under some alternative) |
| `knife_by_bodies` | near the bodies threshold |
| `knife_by_value` | near the value threshold |

## `dataset/monthly_counts.csv`

The monthly counts of Appendix A. For each portal and award month, the supplier contracts in force on 31 July 2025 and their remaining value in pounds.

sha256 `8a3c749a7e1886f04c75bc2ef394ad79671f516a3aa8583c9f7e9ce8672912fc`, 9,759 bytes, 336 records

| field | meaning |
| --- | --- |
| `portal` | cf (Contracts Finder), fts (Find a Tender), pcs (Public Contracts Scotland), sell2wales (Sell2Wales), ted (Tenders Electronic Daily) |
| `month` | the award month (YYYY-MM): the month in which the award is dated (Appendix A) |
| `contracts_in_force_2025_07_31` | supplier contracts in force on 31 July 2025 with that portal and award month |
| `remaining_value_gbp` | their remaining value on 31 July 2025, in pounds |

## `dataset/stated_ends.csv`

The file lists the 1,622 supplier contracts whose end a rule stated after `end_date_source` was set. Rule 9 stated 864 of these ends, rule 10 stated 1, rule 12 stated 647 and rule 18 stated 110. Appendix E.6's 691 contracts are those of rules 12 and 18 that the decision test counts as missing an end. They are 630 contracts of rule 12 and 61 of rule 18. The test's class of each contract, which selects them, is not shipped.

sha256 `28d470da601dd61c4d9b6b1532f6f1a0c5757eea5bbecf7faf04e4e6f8876f59`, 41,117 bytes, 1,622 records

| field | meaning |
| --- | --- |
| `batch` | the supplier contract's key in the stock (with `row`) |
| `row` | the supplier contract's key in the stock (with `batch`) |
| `rule` | the rule that stated the end: 9, 10, 12 or 18 |

## `dataset/supplier_contracts.parquet`

The stock, with one record per supplier contract in force on 31 July 2025 and its remaining value on that date (`live_value`). The field `group_id` is the supplier grouping used for the paper's group figures.

sha256 `aa2a640d0cc5c61b44ff4f14b1797ec29ac534a933a366fc9bd002a3fee4d45a`, 13,158,762 bytes, 341,255 records

| column | meaning |
| --- | --- |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `lot_key` | the lot of the notice the row belongs to |
| `group_id` | the supplier group of the paper's group figures (rule 13 in `docs/rulebook.md`, main grouping). It is a neutral code Gnnnnnn in a random order, or the group's name for the 92 groups of Table E.1. A group's name is `norm:` followed by the name stem of rule 13, or `STEM:` followed by a shared stem. A shared stem joins the names of several companies (from the alias list or a part of the name). A supplier whose cleaned name is empty has `unattributed`. A placeholder found by its wording keeps its group code and is flagged `unit_excluded` |
| `buyer_name` | buyer as published; '[name withheld: possible person]' where it may name a person (`MASKING_POLICY.md`) |
| `value_gbp` | the supplier contract's value in pounds under the rules; `live_value` is the part of it still to run on 31 July 2025 (Section 4.2 of the paper) |
| `fw_tag` | our framework class of the row: `framework`, `call_off` or `direct` |
| `earlier_no_live_value` | true where the interval step gave the record no remaining value (an end before the start, a termination or a judged correction) |
| `public_body_supplier` | true where the supplier is a public body (rule 15); false on every record of this stock |
| `unit_excluded` | true where the row is left out of the unit counts: its supplier is a placeholder or unattributed (rule 1) |
| `end_date` | contract end (main alternative) |
| `end_p25` | end under the 25th-percentile default duration, filled on default ends. On 1,556 of the 1,622 contracts of `dataset/stated_ends.csv` it is the stated end. On 28 contracts with another end source it equals `end_date`. |
| `end_p75` | end under the 75th-percentile default duration, filled on default ends. On 1,613 of the 1,622 contracts of `dataset/stated_ends.csv` it is the stated end. On 28 contracts with another end source it equals `end_date`. |
| `start_date` | contract start |
| `end_date_source` | where the end comes from: published end, published duration (`raw_durationInDays_tender`: the tender's duration), a length filled from the procedure's own start, or a default end. The file holds 13 values, from the most to the least frequent: `cpv_default`, `contract_end`, `raw_durationInDays`, `lot_contractPeriod`, `filled lot length from own start`, `award_contractPeriod`, `lot duration (own or filled)`, `raw_durationInDays_tender`, `default (table)`, `raw_contractPeriod_end`, `notice_contractPeriod`, `filled tender length from own start`, `raw_one_day`. For 1,622 supplier contracts, the field still holds a default although rules 9, 10, 12 and 18 stated the end. Those rules take the end from an earlier notice, a modification, a removed copy or a two-reader verdict. The file `dataset/stated_ends.csv` marks these contracts, and Table 3 of the paper counts their ends as stated |
| `ref_frac_remaining` | share of the contract's term remaining on 31 July 2025, for records of the first part; used only for PFI contracts, of which the 2025 stock holds none |
| `pfi_flag` | true where the contract is a PFI contract |
| `in_force_date` | date from which the contract counts as in force; where filled it equals `start_date`. Outside the first part it is filled on 3 records; where it is empty, `start_date` is used |
| `earlier_live_excluded` | true where the record was left out of the stock at the interval step; false on every record of this stock |
| `notice_type` | the notice's form code where the portal gives one, else a label of the source it was compiled from (such as `CF_compiled` or `FTS_unspecified`) |
| `group_before_merges` | the supplier group of the main grouping before rule 13's ownership merges (and before a record naming two members of one merged group joins that group) and before a supplier field that is a bare company number joins the group of that number: a code of the same map as `group_id`, or the group's name for a group of Table E.1. Where it differs from `group_id`, `group_moved_by` gives the reason |
| `group_moved_by` | why `group_id` differs from `group_before_merges`. Its values are `none` (it does not) and `ownership merge` (rule 13: the member group joined its merged group, `validation/ownership/ownership_merges.csv`). A third value, `company number`, means that the supplier field is a bare company number and the contract joins the group of that number where Companies House confirms it. The fourth is `record of two members of a merged group`, a record whose supplier field gives two member companies of one merged group |
| `flag_buyer_agent_portal` | the frame's own flag, set before rule 14: true where the buyer was marked as a portal or agent that buys for others. Under rule 14, a buyer is also flagged when its name matches a pattern of `dataset/buyer_agent_names.csv`. 30,302 supplier contracts of the stock match one on the stock's buyer name, before the fixes of `dataset/buyer_name_fixes.csv`, and 304 of them carry this flag too. So this field alone does not give the share of Table 3 |
| `buyer_norm` | buyer name normalised for matching; for a withheld buyer name, the neutral code of `buyer_body_id` |
| `buyer_body_id` | B and five digits for a normalised buyer name in the pipeline's own name table, else N: and a normalised form of the name; W and five digits, in a random order, where withheld |
| `buyer_type` | a coarser buyer type set before rule 14: central, local, health or unknown. The five types of rule 14 are `new_type` in `dataset/buyer_types.parquet`, joined on source, ocid and buyer name after the buyer names of `dataset/buyer_name_fixes.csv` (key, new_buyer) replace the stock's (rule 14) |
| `fix_dedupe_within` | true where the row is a repeat within its notice (an alternative removes it) |
| `fix_dedupe_across` | true where the row repeats across the notices of a procedure (an alternative removes it) |
| `live_value` | remaining value on 31 July 2025, in pounds (the stock's best estimate is its sum) |
| `supplier_company_number` | the supplier's company number where it is confirmed (Appendix A of the paper): the notice gives the number for the supplier, and the supplier's name matches a current or former name Companies House holds for that number, in full, in its distinctive words or closely; in the first part, a number listed with the supplier or on a notice with one supplier counts without the name test. It is written `GB-COH-` and the number, and is empty otherwise |
| `known_date` | the date by which the award is dated (Appendix A of the paper). On Tenders Electronic Daily it is the award date plus the median delay to publication. On Contracts Finder it is the procedure's earliest publication in the first part of the collection, and the award notice's own publication in the second. It is not the publication date of Section 4.3. It can be later than the stock date, and its month is the award month of Tables A.1 and A.2 |
| `best_gbp` | remaining value in pounds under the best-estimate rules, without three steps that `live_value` includes: earlier-notice ends, rule 18's verdicts and gross-only Procurement Act values (362 records differ). The final value is `live_value` |
| `best_scale` | the scale recorded with the value: 1 on 340,959 supplier contracts and 0 on 296 supplier contracts |
| `batch` | the part of the collection the row comes from, by source and coverage: `first_part_cf_fts_ted` (the first part: Contracts Finder to 2023, Find a Tender from 2024, Tenders Electronic Daily); `cf_award_stage_2024_2025` (Contracts Finder award-stage records, January 2024 to February 2025); `cf2024` (Contracts Finder compiled records of 2024); `fts2122` (Find a Tender, 2021 and 2022); `fts2023` (Find a Tender compiled records to 2023); `pcs` (Public Contracts Scotland); `sell2wales` (Sell2Wales) |
| `row` | row number within its batch |

## `expected_outputs/checked_figures.csv`

Each figure that `code/reproduce.py` checks and `printed_figures.csv` does not list, with its registered value. Of these, 33 are recomputed from the data files and 17 are taken from the recorded bridge. No place is given for them in the file. The paper prints some of them at places bound to another key or to no key, and some not at all.

sha256 `28578cc894ad1bc7bf841316afe8883ad7bc903cb5ff7a8971be13ab948d137a`, 2,911 bytes, 50 records

| field | meaning |
| --- | --- |
| `key` | the figure's key |
| `value` | the registered value (pounds, counts, shares as fractions) |
| `unit` | the value's unit |
| `display` | the printed form of the figure; several forms are separated by ' \| ' |

## `expected_outputs/printed_figures.csv`

Each figure whose key is carried by a number of `printed_numbers.csv`. It gives the registered value and, where it has one, the unit, the places where a printed number is bound to its key, and the forms it prints in.

sha256 `fa4757b846bac3bf948d21e93a668328212edf700fbba4b2f01ea20d37123903`, 47,714 bytes, 650 records

| field | meaning |
| --- | --- |
| `key` | the figure's key |
| `printed_in` | the places where a printed number is bound to the key |
| `value` | the registered value (pounds, counts, shares as fractions) |
| `unit` | the value's unit |
| `display` | the printed form; several forms are separated by ' \| '; a whole number up to twenty can print as a word |

## `expected_outputs/printed_numbers.csv`

The numbers the paper prints. A figure of the text carries the key bound to it at that place, once for each place. A table cell that holds a digit carries the key of the figure printed in it, if any. A table cell comes with the table check of `code/reproduce.py` that compares it, if any. A number up to twenty can print as a word. Numbers in the text with no key are left out. These are years, dates, section, table, rule and claim numbers, definitions, method constants and cited figures.

sha256 `5fc5f018185610a754aed8a4f54e0f858c7faa51b94d3997b7c5194a0ed31422`, 150,016 bytes, 2,122 records

| field | meaning |
| --- | --- |
| `n` | the number's position in the list |
| `kind` | `figure` (a figure of the text bound to a key, at one place) or `table cell` (a table cell that holds a digit) |
| `printed_in` | where the paper prints it |
| `row` | for a table cell: the table's row, 0 for the header and 1 for the first row below it |
| `column` | for a table cell: the table's column, 0 for the first |
| `display` | the printed form |
| `key` | the key bound to the number at that place, as listed in `printed_figures.csv`; empty where none is bound |
| `table_check` | the table check of `code/reproduce.py` for the cell's table (empty where none) |

## `expected_outputs/table_A1.csv`



sha256 `b6a45205ad3af282120e7464caf0306655da13227d8d976b57df024107098e12`, 519 bytes, 6 records

The table as the paper prints it, a header line and then one line per printed line.

| field | type | meaning |
| --- | --- | --- |
| `Portal` | text | as printed in Table A.1 |
| `Award months of the contracts in force` | text | as printed in Table A.1 |
| `Supplier contracts in force` | text | as printed in Table A.1 |
| `Remaining value` | text | as printed in Table A.1 |
| `Share of remaining value with a publication date from the portal` | text | as printed in Table A.1 |

## `expected_outputs/table_A2.csv`



sha256 `5edf5d59d25542d45356de0d56828c0ffd4a886d214ad051941bdbaeaf88d2ea`, 691 bytes, 12 records

The table as the paper prints it, a header line and then one line per printed line.

| field | type | meaning |
| --- | --- | --- |
| `Year of award` | integer | as printed in Table A.2 |
| `Contracts Finder` | text | as printed in Table A.2 |
| `Find a Tender` | text | as printed in Table A.2 |
| `Tenders Electronic Daily` | text | as printed in Table A.2 |
| `Public Contracts Scotland` | text | as printed in Table A.2 |
| `Sell2Wales` | text | as printed in Table A.2 |

## `expected_outputs/table_A3.csv`



sha256 `46149963d74dcccc79ae1ef57c13788f1522cb9b6bcbe0ff3185de09ecf9bb2c`, 232 bytes, 6 records

The table as the paper prints it, a header line and then one line per printed line.

| field | type | meaning |
| --- | --- | --- |
| `Portal` | text | as printed in Table A.3 |
| `Share of supplier contracts` | text | as printed in Table A.3 |
| `Share of remaining value` | text | as printed in Table A.3 |

## `expected_outputs/table_B1.csv`



sha256 `803d3b2f28dd5f09fa814244e5d1fe507b6672cd1c99bfe421723abdeec33d73`, 10,352 bytes, 118 records

The table as the paper prints it, a header line and then one line per printed line.

| field | type | meaning |
| --- | --- | --- |
| `Line` | text | as printed in Table B.1 |
| `Supplier contracts on the line` | text | as printed in Table B.1 |
| `Change` | text or number | as printed in Table B.1 |

## `expected_outputs/table_E1.csv`



sha256 `784ad073abb96702c76c9af7c0b8eda19335a96b02a3aa6dd08d15d08ad4f1c0`, 6,038 bytes, 92 records

The table as the paper prints it, a header line and then one line per printed line.

| field | type | meaning |
| --- | --- | --- |
| `Supplier group` | text | as printed in Table E.1 |
| `List status` | text | as printed in Table E.1 |
| `Bodies` | text | as printed in Table E.1 |
| `Buyer types` | integer | as printed in Table E.1 |
| `Value per year, £m` | text | as printed in Table E.1 |
| `Near a threshold` | text | as printed in Table E.1 |

## `expected_outputs/table_E3.csv`



sha256 `b39ab996b2e93e3c2416f82611550ed37bf5c327559340e4e276655af0ba1edd`, 467 bytes, 6 records

The table as the paper prints it, a header line and then one line per printed line.

| field | type | meaning |
| --- | --- | --- |
| `Claim` | text | as printed in Table E.3 |
| `Expert` | text | the rating of the expert, who has long experience of UK procurement data and worked on the study (Section 4.5 of the paper), as printed in Table E.3 |
| `Gemini Argon` | text | as printed in Table E.3 |
| `Gemini 3.1 Pro` | text | as printed in Table E.3 |
| `GPT-5.4` | text | as printed in Table E.3 |
| `GPT-6.1 Sol` | text | as printed in Table E.3 |
| `Claude Fable 5.1` | text | as printed in Table E.3 |

## `expected_outputs/table_E4.csv`



sha256 `9e93134b6da8b242badf68ea527926e43b5cd2fe5bbfc995656c63e7ff284633`, 295 bytes, 7 records

The table as the paper prints it, a header line and then one line per printed line.

| field | type | meaning |
| --- | --- | --- |
| `Claim` | text | as printed in Table E.4 |
| `Models above the expert` | integer | as printed in Table E.4 |
| `Equal` | integer | as printed in Table E.4 |
| `Below` | integer | as printed in Table E.4 |
| `Spread of the model ratings` | number | as printed in Table E.4 |

## `validation/ownership/list_status_outcomes.csv`

Rule 19 in Appendix B.1 of the paper. The list status of each merged group (rule 13), judged by two blind readers from the companies' ownership chains. These 14 groups are among the 71 groups that two blind readers judged (Section 4.4 of the paper), and 4 of them are on a list. The verdicts on the other 57 groups are not shipped, because their reasons name owning companies outside the 92 groups.

sha256 `bef04e8d4b377877bcd6b678a55f1d284d397dee779a226e834754e1fe21ca76`, 902 bytes, 14 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `group` | supplier group id (as group_id) |
| `r1` | the first reader's answer, one of `cabinet_office`, `neither`: the list the group is on, or neither |
| `r2` | the second reader's answer, in the same form |
| `agree` | true where the two readers gave the same answer |
| `entry` | the list entry the readers matched the group to |
| `final_status` | the list status taken (on a list, on neither) |

## `validation/ownership/ownership_chains.csv`

The company-level ownership chains used for rules 2, 13, 15 and 19 (Companies House, 31 July 2025). It gives company number and name, the controlling company's number and name, its kind and its share band. Individuals are not named. The fields are taken from Companies House records, which are not shipped as downloaded. By a search on the name, 469 records (437 companies, 467 records for buyers) were found, and such a record can be of another company of the same name. Owner names are as Companies House gives them, spelling included; the kind `super-secure` marks a controller whose details Companies House withholds. One company, 16284105, was incorporated on 28 February 2025, after the earliest start of the contracts in its supplier group (March 2018).

sha256 `588df88ac8b482f2706fc4eb8b8442d0b0f7d694a6f6620281b890ab420af8c4`, 96,462 bytes, 1,163 records

| column | meaning |
| --- | --- |
| `company_number` | the company's number (Companies House) |
| `company_name` | the company's registered name (Companies House) |
| `owner_number` | the controlling company's number, where it has one |
| `owner_name` | the controlling entity's registered name (a company or legal person; individuals are not named) |
| `owner_kind` | the controlling entity's kind in Companies House (corporate-entity, legal-person, ...) |
| `share_band` | the controlling entity's share band (25-50%, 50-75%, 75-100%) or control |
| `individual_owners` | 'individual(s)' where one or more individuals hold control of the company (not named), else empty |

## `validation/ownership/ownership_merges.csv`

Rule 13's ownership merges: one line per member group, with the merged group it joined under one ultimate controlling company on 31 July 2025. The member groups are groups of `group_before_merges` in `dataset/supplier_contracts.parquet`, and the merged groups are groups of `group_id` there and of `group` in `dataset/footprint_by_alternative.parquet`.

sha256 `4b98a1ff1ffcbc4dd2fe901b486d142bf31109a4d3c86a62a3799713757245fa`, 2,796 bytes, 33 records

| field | meaning |
| --- | --- |
| `merged_group` | the merged group (as `group_id` in `dataset/supplier_contracts.parquet`) |
| `member_group` | a member group before the merge (as `group_before_merges` in `dataset/supplier_contracts.parquet`) |
| `main_member` | True for one member group per merged group, the first by name among the members listed in the footprint table; else False |
| `parent_uk` | the parent's main UK company (the merged group's name) |
| `ultimate` | the ultimate controlling company on 31 July 2025 (Companies House) |

## `validation/ownership/strategic_supplier_list_matches.csv`

The Cabinet Office's published lists of strategic suppliers (September 2017 and July 2025). For each list company, its candidate supplier groups. The field `in_main` marks the group taken in the main match, before ownership merges. The verdict of the one model reader is given where that reader judged the match (Table B.2 of the paper). The final list status of the groups of Table E.1 is in `dataset/footprint_groups.csv` (`list_status`).

sha256 `c9271ddfa03695bea3ea798912789f0a0125dbaf9bffa71f25ae8ca0e6b95af1`, 54,355 bytes, 439 records

| column | meaning |
| --- | --- |
| `strategic_supplier` | the company's name as printed on the Cabinet Office's published list of strategic suppliers |
| `list_name` | the list's title as the file writes it: `Crown Representatives and strategic suppliers` (2025) or `Crown Representatives and Strategic Suppliers (September 2017)` |
| `list_version` | the list version: 2017-09 (September 2017) or 2025-07-01 (updated 1 July 2025) |
| `valid_from` | first date the list version was in force (the document's date) |
| `valid_to` | last date the list version is taken as in force (2017-09: 14 January 2018, the stock date of the Carillion case; 2025-07-01: 31 July 2025, the stock date) |
| `group_id` | the supplier group the list company is taken as: a Table E.1 group id, or a neutral code Gnnnnnn (MASKING_POLICY.md) |
| `ch_number` | the Companies House numbers on the group's rows that the match used (';'-joined; empty where the match used none) |
| `in_main` | True where the group was taken as the list company in the main match, before ownership merges; the final list status of a Table E.1 group is in `dataset/footprint_groups.csv` |
| `census_verdict` | the verdict on the match, by one model reader: correct, wrong or cannot_judge (empty where the row was not judged) |
| `census_confirmed` | True where the one model reader confirmed the match and the group was taken in the main match (`in_main`) |

## `validation/ratings/answers_claude_fable_5_1.md`

The answer of Claude Fable 5.1 to the rating prompt (Table E.3), as returned: claim, rating, main reason and comment. The header gives the model and the first 8 characters of the prompt's sha256.

sha256 `92f13def22cf5ce98fac8bb79e23f15258520846dca37ca2ef466afaa84d9125`, 1,662 bytes

## `validation/ratings/answers_gemini_3_1_pro.md`

The answer of Gemini 3.1 Pro to the rating prompt (Table E.3), as returned: claim, rating, main reason and comment. The header gives the model and the first 8 characters of the prompt's sha256.

sha256 `a06fac4515071a19670711aaa7df451c264f0a322744dadab2a07fbeafb41bde`, 1,291 bytes

## `validation/ratings/answers_gemini_argon.md`

The answer of Gemini Argon to the rating prompt (Table E.3), as returned: claim, rating, main reason and comment. The header gives the model and the first 8 characters of the prompt's sha256.

sha256 `668f29439b60e81ea965d7aeffaba4cf08e89872fe0008fedd86cf7c32b1ce18`, 2,474 bytes

## `validation/ratings/answers_gpt_5_4.md`

The answer of GPT-5.4 to the rating prompt (Table E.3), as returned: claim, rating, main reason and comment. The header gives the model and the first 8 characters of the prompt's sha256.

sha256 `0df6d17fb63c49c5c023e0d3f580a365e3c1490bb98006067386a59fe92a919d`, 2,301 bytes

## `validation/ratings/answers_gpt_6_1_sol.md`

The answer of GPT-6.1 Sol, used through Perplexity, to the rating prompt (Table E.3), as returned: claim, rating, main reason and comment. The header gives the model and the first 8 characters of the prompt's sha256.

sha256 `001f496076eb3dc3549dc08e1b42c811add5a130977b4326f48fdc5f0764f0e9`, 2,258 bytes

## `validation/ratings/prompt.txt`

The rating prompt. Each model got this one plain-text message, with the six claims, their evidence, the five criteria and the three levels (Section 4.5, Appendix E.3). Its figures are those of the rating sheet, and most differ from the paper's (Appendix E.3).

sha256 `633b9c1052970c8b46f2574734302c07da5e0ccae37be84422c8aeea9348acac`, 19,564 bytes

## `validation/samples/blind_sample_sheet_1.csv`

The sample sheet of one of the blind checks, sheet 1 of 5. It holds every contract with a published value of £1bn or more that had remaining value and no earlier check of its value. Each was judged by one blind reader under rule 18. The paper gives the check in Table B.2, as the largest contracts with one blind reader each, and in Appendix B.3. The sheet holds keys, values and dates and no notice title; a `lot_key` can be a lot's title.

sha256 `65315ab0288b36228ef1929489a8657db82ad31938d1d28a936a454c5db3f033`, 7,764 bytes, 42 records

| column | meaning |
| --- | --- |
| `sample_id` | the check's sample id |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `notice_ids` | the notice ids of the sampled award on its portal |
| `release_id` | the OCDS release id of the sampled award |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice |
| `lot_key` | the lot of the notice the row belongs to |
| `supplier_position` | the supplier's position on the award, counted from 0 |
| `value_gbp` | the record's value in pounds in the data from which the check was drawn |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |
| `asof_date` | the stock date the sample was drawn for (31 July 2025) |

## `validation/samples/blind_sample_sheet_2.csv`

The sample sheet of one of the blind checks, sheet 2 of 5: five contracts of sheet 1 that the first reader left unsettled. Each was judged by one blind reader under rule 18. The paper gives the check in Table B.2, as the largest contracts with one blind reader each, and in Appendix B.3. The sheet holds keys, values and dates and no notice title; a `lot_key` can be a lot's title.

sha256 `f5a151a2355f38913bded89fd2c6f521d16067df321266a18f2439df2a419961`, 948 bytes, 5 records

| column | meaning |
| --- | --- |
| `sample_id` | the check's sample id |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `notice_ids` | the notice ids of the sampled award on its portal |
| `release_id` | the OCDS release id of the sampled award |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice |
| `lot_key` | the lot of the notice the row belongs to |
| `supplier_position` | the supplier's position on the award, counted from 0 |
| `value_gbp` | the record's value in pounds in the data from which the check was drawn |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |
| `asof_date` | the stock date the sample was drawn for (31 July 2025) |

## `validation/samples/blind_sample_sheet_3.csv`

The sample sheet of one of the blind checks, sheet 3 of 5. It holds the 150 contracts with the most remaining value among those with £250m or more remaining and no earlier check of their value. They run down to £296m remaining. Each was judged by one blind reader under rule 18. The paper gives the check in Table B.2, as the largest contracts with one blind reader each, and in Appendix B.3. The sheet holds keys, values and dates and no notice title; a `lot_key` can be a lot's title.

sha256 `d06004672db214cc14ffeb54e501d2097d7b81e45d4621ff394f10579fab1b4f`, 28,097 bytes, 150 records

| column | meaning |
| --- | --- |
| `sample_id` | the check's sample id |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `notice_ids` | the notice ids of the sampled award on its portal |
| `release_id` | the OCDS release id of the sampled award |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice |
| `lot_key` | the lot of the notice the row belongs to |
| `supplier_position` | the record's place among the stock's records of the same award and lot, as k of n |
| `value_gbp` | the record's value in pounds in the data from which the check was drawn |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |
| `asof_date` | the stock date the sample was drawn for (31 July 2025) |

## `validation/samples/blind_sample_sheet_4.csv`

The sample sheet of one of the blind checks, sheet 4 of 5: the largest contracts of £250m to £500m of remaining value not on sheet 3. Each was judged by one blind reader under rule 18. The paper gives the check in Table B.2, as the largest contracts with one blind reader each, and in Appendix B.3. The sheet holds keys, values and dates and no notice title; a `lot_key` can be a lot's title.

sha256 `f0e0611753d09e3eaa9236d138f2fb9f11fba0e273893ea03f4000a68579615a`, 7,131 bytes, 37 records

| column | meaning |
| --- | --- |
| `sample_id` | the check's sample id |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `notice_ids` | the notice ids of the sampled award on its portal |
| `release_id` | the OCDS release id of the sampled award |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice |
| `lot_key` | the lot of the notice the row belongs to |
| `supplier_position` | the record's place among the stock's records of the same award and lot, as k of n |
| `value_gbp` | the record's value in pounds in the data from which the check was drawn |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |
| `asof_date` | the stock date the sample was drawn for (31 July 2025) |

## `validation/samples/blind_sample_sheet_5.csv`

The sample sheet of one of the blind checks, sheet 5 of 5. It holds 60 contracts drawn at random from the 333 that had £100m to £250m remaining and no other value check. Each was judged by one blind reader under rule 18. The paper gives the check in Table B.2 and in Appendix B.3. Table B.2 counts these 60 contracts on their own and again with the largest contracts. The sheet holds keys, values and dates and no notice title; a `lot_key` can be a lot's title.

sha256 `7235772dea5764a36b65d8edb50becfcd3151086dbf3c6cafeeeca9aafbeba6a`, 11,077 bytes, 60 records

| column | meaning |
| --- | --- |
| `sample_id` | the check's sample id |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `notice_ids` | the notice ids of the sampled award on its portal |
| `release_id` | the OCDS release id of the sampled award |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice |
| `lot_key` | the lot of the notice the row belongs to |
| `supplier_position` | the record's place among the stock's records of the same award and lot, as k of n |
| `value_gbp` | the record's value in pounds in the data from which the check was drawn |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |
| `asof_date` | the stock date the sample was drawn for (31 July 2025) |

## `validation/samples/framework_notices_outcomes.csv`

Two blind readers' verdicts on the sample of 30 supplier contracts drawn from framework award notices.

sha256 `7fb1128277aa6b4da4ceae7f476e47da1604a7ccf988139c89f5b5122d83dd2a`, 3,838 bytes, 30 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `key` | supplier contract key: batch:row |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `buyer` | buyer as published (withheld as buyer_name) |
| `lot` | the lot of the notice |
| `lv` | remaining value on 31 July 2025 in pounds |
| `letters` | the two readers' answer letters (reader 1/reader 2) |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |
| `any_b` | true where either reader judged a framework ceiling |
| `value1` | reader 1's value |
| `value2` | reader 2's value |

## `validation/samples/framework_notices_sample.csv`

A sample of 30 supplier contracts on framework award notices, drawn with probability proportional to remaining value (seed 252) for a blind check of rule 6.

sha256 `ff23b906a95ed1923273fa67ff0e6e200f4806cb8771f20f30b5edfcc572a003`, 4,312 bytes, 30 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `key` | supplier contract key: batch:row |
| `lv` | remaining value on 31 July 2025 in pounds |
| `val` | the value counted in pounds |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `buyer_name` | buyer as published; '[name withheld: possible person]' where it may name a person (`MASKING_POLICY.md`) |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |
| `lot_key` | the lot of the notice the row belongs to |

## `validation/samples/calloffs_by_method_rule18_outcomes.csv`

Two blind readers' verdicts on call-offs by procurement method (rule 18) in Table B.2 of the paper: the 20 largest, and 60 drawn in proportion to value. The file has 80 records. The field `value` is each item's remaining value in pounds when the sample was drawn, and `weight` its sampling weight.

sha256 `0fadf9440fe47149da949fd926f9fdbedc64a80048e5a66bdcde9be1c1dd6ef7`, 8,390 bytes, 80 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `key` | supplier contract key: batch:row |
| `v1` | the first reader's verdict letter (a: the contract's own value, b: a framework ceiling, c: a copy, d: a wrong figure, e: a sum the buyer does not pay, f: unclear) |
| `v2` | the second reader's verdict letter (as v1) |
| `value1` | reader 1's value |
| `value2` | reader 2's value |
| `agreed` | true where the two readers agreed |
| `pair` | the two readers' verdicts, reader 1's then reader 2's: verdict letters (as v1), or a correction a reader gave |
| `value` | the item's remaining value in pounds when the sample was drawn, used as the size measure of the sample; the readers' figures are `value1` and `value2` |
| `weight` | the item's sampling weight: 1 in the stratum of the 20 largest; the inverse of the selection probability in the stratum drawn in proportion to size |
| `stratum` | the sampling stratum: `20 largest`, or `PPS 60`, the 60 drawn with probability proportional to `value` |

## `validation/samples/framework_places_rule18_outcomes.csv`

Two blind readers' verdicts on single-supplier awards given no value as framework places (rule 18) in Table B.2 of the paper. The file has 245 records, 214 of them agreed. The field `value` is each item's remaining value in pounds when the sample was drawn; every item has the weight 1.

sha256 `2e028d56dc9ed702f8ad3a3ad4e98b1e89185522760afff8a7927e6eb5eab036`, 16,226 bytes, 245 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `key` | supplier contract key: batch:row |
| `v1` | the first reader's verdict letter (a: the contract's own value, b: a framework ceiling, c: a copy, d: a wrong figure, e: a sum the buyer does not pay, f: unclear) |
| `v2` | the second reader's verdict letter (as v1) |
| `value1` | reader 1's value |
| `value2` | reader 2's value |
| `agreed` | true where the two readers agreed |
| `pair` | the two readers' verdicts, reader 1's then reader 2's: verdict letters (as v1), or a correction a reader gave |
| `value` | the item's remaining value in pounds when the sample was drawn; the readers' figures are `value1` and `value2` |
| `weight` | the item's sampling weight (1 for every item) |
| `stratum` | the sampling stratum |

## `validation/two_readers/contracts_with_reader_verdict.csv`

The supplier contracts (`batch` and `row`) that carry a blind reader's verdict, apart from the transparency and start check and 54 of the 80 call-offs by procurement method. It holds the other 26: the 20 largest and 6 of the 60 drawn.

sha256 `40ec73ef5aa08327cac8969ca08e363079dd5ecd33fc318a2b04384f30ea28f7`, 21,070 bytes, 898 records

| column | meaning |
| --- | --- |
| `batch` | the part of the collection the row comes from, by source and coverage: `first_part_cf_fts_ted` (the first part: Contracts Finder to 2023, Find a Tender from 2024, Tenders Electronic Daily); `cf_award_stage_2024_2025` (Contracts Finder award-stage records, January 2024 to February 2025); `cf2024` (Contracts Finder compiled records of 2024); `fts2122` (Find a Tender, 2021 and 2022); `fts2023` (Find a Tender compiled records to 2023); `pcs` (Public Contracts Scotland); `sell2wales` (Sell2Wales) |
| `row` | row number within its batch |

## `validation/two_readers/values_1bn_awards.csv`

Two-reader check of the awards with a published value above £1bn, each award with the readers' combined outcome.

sha256 `c720b469525e624530c1b2792882fac13b5212fb26d8f6f1f837a10b89ea4144`, 9,047 bytes, 45 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `rows` | number of rows |
| `samples` | the sample ids of the award's rows |
| `portal` | publishing portal, by its full name |
| `notice` | the notice's ocid |
| `v1` | the first reader's verdict letter (a: the contract's own value, b: a framework ceiling, c: a copy, d: a wrong figure, e: a sum the buyer does not pay, f: unclear) |
| `v2` | the second reader's verdict letter (as v1) |
| `gbp1` | the first reader's figure in pounds |
| `gbp2` | the second reader's figure in pounds |
| `value` | the figure both readers gave, in pounds, where they agreed on it (empty otherwise) |
| `start` | start date set |
| `end` | end date set |
| `dates_from` | the source of the dates used in the stock (both readers' where they agree, else the pipeline's dates of the award) |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |
| `restore` | the remaining value restored by the check, in pounds |
| `upper_restore` | the remaining value restored at the larger figure among the readers who judged it the contract's own or a sum the buyer does not pay, in pounds; used only in this check's own upper-bound total. The upper grouping, the range top and the best estimate do not use it |
| `restored_first_row` | the remaining value on 31 July 2025 of the award's first supplier contract if its value before the rules is restored, in pounds (that contract's `restored_remaining` in `values_1bn_contract_rows.csv`) |

## `validation/two_readers/values_1bn_contract_rows.csv`

The supplier contracts of the awards in the £1bn check.

sha256 `fe6a151ee6b1b6bae0010b0b697024e383348276d8455011c173f6e76863e8ee`, 9,189 bytes, 53 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `sample_id` | the check's sample id |
| `batch` | the part of the collection the row comes from, by source and coverage: `first_part_cf_fts_ted` (the first part: Contracts Finder to 2023, Find a Tender from 2024, Tenders Electronic Daily); `cf_award_stage_2024_2025` (Contracts Finder award-stage records, January 2024 to February 2025); `cf2024` (Contracts Finder compiled records of 2024); `fts2122` (Find a Tender, 2021 and 2022); `fts2023` (Find a Tender compiled records to 2023); `pcs` (Public Contracts Scotland); `sell2wales` (Sell2Wales) |
| `row` | row number within its batch |
| `portal` | publishing portal, by its full name |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice |
| `pre_value` | the value before the rules gave it none, in pounds |
| `restored_remaining` | remaining value if restored, in pounds |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |
| `frame_start` | the frame's start date |
| `frame_end` | the frame's end date |

## `validation/two_readers/values_1bn_reader1.csv`

The first blind reader's verdicts in the £1bn check (values and verdicts, without quotes).

sha256 `c6626de5c1ddb660d38aa3146cf50a12a3757ddd5e3031e99ecfa443a511df9c`, 1,611 bytes, 45 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `verdict` | the reader's verdict letter (as v1) |
| `value` | the reader's figure in pounds (empty where the reader gave none) |
| `currency` | the published currency |
| `start` | start date set |
| `end` | end date set |

## `validation/two_readers/values_1bn_reader2.csv`

The second blind reader's verdicts in the £1bn check (values and verdicts, without quotes).

sha256 `c4c000ce80d2b319ef33b23bdbb4ec742cdaca9750ef0ed79c465cbd2a71e89a`, 1,603 bytes, 45 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `verdict` | the reader's verdict letter (as v1) |
| `value` | the reader's figure in pounds (empty where the reader gave none) |
| `currency` | the published currency |
| `start` | start date set |
| `end` | end date set |

## `validation/two_readers/values_250m_awards.csv`

Two-reader check of the awards of £250m or more, each award with the readers' outcome.

sha256 `1524f9671cd967fad79f6516e96fa8eff4536328868478a0f126dc96b753c022`, 7,297 bytes, 58 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `rows` | number of rows |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `portal` | publishing portal, by its full name |
| `v1` | the first reader's verdict letter (a: the contract's own value, b: a framework ceiling, c: a copy, d: a wrong figure, e: a sum the buyer does not pay, f: unclear) |
| `v2` | the second reader's verdict letter (as v1) |
| `gbp1` | the first reader's figure in pounds |
| `gbp2` | the second reader's figure in pounds |
| `value` | the figure both readers gave, in pounds, where they agreed on it (empty otherwise) |
| `start` | start date set |
| `end` | end date set |
| `dates_from` | the source of the dates used in the stock (both readers' where they agree, else the pipeline's dates of the award) |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |

## `validation/two_readers/values_250m_contract_rows.csv`

The supplier contracts of the awards in the £250m check.

sha256 `39b5237177af10ffe45264bb1df469ffe04c6c310baa896e5322229aa5ac6225`, 10,272 bytes, 59 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `sample_id` | the check's sample id |
| `batch` | the part of the collection the row comes from, by source and coverage: `first_part_cf_fts_ted` (the first part: Contracts Finder to 2023, Find a Tender from 2024, Tenders Electronic Daily); `cf_award_stage_2024_2025` (Contracts Finder award-stage records, January 2024 to February 2025); `cf2024` (Contracts Finder compiled records of 2024); `fts2122` (Find a Tender, 2021 and 2022); `fts2023` (Find a Tender compiled records to 2023); `pcs` (Public Contracts Scotland); `sell2wales` (Sell2Wales) |
| `row` | row number within its batch |
| `portal` | publishing portal, by its full name |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice |
| `lot_key` | the lot of the notice the row belongs to |
| `pre_value` | the value before the rules gave it none, in pounds |
| `remaining_if_restored` | remaining value on 31 July 2025 if the value is restored, in pounds |
| `line` | a bridge line id; on 53 records it is `rule6_over_1bn_removed`, a line that holds no supplier contract in `dataset/bridge_steps.json` |
| `frame_start` | the frame's start date |
| `frame_end` | the frame's end date |

## `validation/two_readers/largest_awards_again.csv`

Two-reader verdicts on the largest awards.

sha256 `fac6f68a75b1d0eccbeb0917094166a528830797c04f0a4e17e300fe366a1e15`, 3,739 bytes, 19 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `set` | the class of the award judged: one reader could not tell; one reader's correction; or £250m or more remaining, no verdict |
| `key` | supplier contract key: batch:row |
| `pair` | the two readers' verdicts, reader 1's then reader 2's: verdict letters (as v1), or a correction a reader gave |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |
| `value_gbp` | the figure the readers' verdict gives the record (empty where it gives no value; 0 for the merged copy counted on the other member) |
| `value_before_check` | the record's value in pounds before this check |
| `remaining_before_check` | the record's remaining value on 31 July 2025 before this check, in pounds (0 where a rule had already given it none) |
| `reader_start` | the start date the readers gave |
| `reader_end` | the end date the readers gave |
| `both_start_after_stock_date` | true where every reader of the award gave a start after 31 July 2025 (one reader for a correction) |
| `note` | our note on the decision (no notice text) |

## `validation/two_readers/largest_awards_again_contract_rows.csv`

The supplier contracts of the awards judged in that check.

sha256 `77c4b10975b1b1c4fa3aa485c005db8c601184eeaaa690dbc2916d4fee3d4068`, 3,633 bytes, 19 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `sample_id` | the check's sample id |
| `set` | the class of the award judged: one reader could not tell; one reader's correction; or £250m or more remaining, no verdict |
| `batch` | the part of the collection the row comes from, by source and coverage: `first_part_cf_fts_ted` (the first part: Contracts Finder to 2023, Find a Tender from 2024, Tenders Electronic Daily); `cf_award_stage_2024_2025` (Contracts Finder award-stage records, January 2024 to February 2025); `cf2024` (Contracts Finder compiled records of 2024); `fts2122` (Find a Tender, 2021 and 2022); `fts2023` (Find a Tender compiled records to 2023); `pcs` (Public Contracts Scotland); `sell2wales` (Sell2Wales) |
| `row` | row number within its batch |
| `portal` | publishing portal, by its full name |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `award_id` | the award's id within the notice; `nan` where the record holds none |
| `lot_key` | the lot of the notice the row belongs to |
| `value_gbp` | the record's value in pounds in the data from which the check was drawn |
| `lv` | remaining value on 31 July 2025 in pounds |
| `start_date` | contract start |
| `end_date` | contract end (main alternative) |

## `validation/two_readers/calloffs_250m_awards.csv`

Two-reader verdicts on four awards, with the agreed value, the value before the check and the remaining value if restored.

sha256 `f8647febdeedc53a0f146b7fff71c770ae8361f6fceafc15244edadb5bef5865`, 505 bytes, 4 records

| column | meaning |
| --- | --- |
| `award` | the award's id in the check |
| `key` | supplier contract key: batch:row |
| `pair` | the two readers' verdicts, reader 1's then reader 2's: verdict letters (as v1), or a correction a reader gave |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |
| `value_gbp` | the record's value in pounds in the data from which the check was drawn |
| `value_before_check` | the record's value in pounds before this check |
| `remaining_if_restored` | remaining value on 31 July 2025 if the value is restored, in pounds |
| `currency1` | the currency the first reader found |
| `currency2` | the currency the second reader found |

## `validation/two_readers/value_and_copy_checks_items.csv`

The items of a two-reader check (keys, notices, buyers).

sha256 `50b735b99c50ef59de91ee318cfc193abc8e23dd63196ae2311321ca7cf0d1dc`, 32,385 bytes, 197 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `part` | the part of the check the item belongs to: awards of £250m or more; call-offs whose own value differs from the compiled value; call-offs at 9.9 times their tender value or more; possible copies under another name or title; two notices of one facilities contract; three named awards |
| `kind` | kind of item or row |
| `record` | which record of a pair (A or B); A where the item is not a pair |
| `key` | supplier contract key: batch:row |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `buyer` | buyer as published (withheld as buyer_name) |
| `lot_key` | the lot of the notice the row belongs to |

## `validation/two_readers/value_and_copy_checks_outcomes.csv`

Two-reader verdicts of that check, with agreed values, dates and outcome per item.

sha256 `a83aad30c0cbf84a0137a7f434a5377432d3e73752f05bbb839d70c7ae386ed6`, 23,469 bytes, 122 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `part` | the part of the check the item belongs to: awards of £250m or more; call-offs whose own value differs from the compiled value; call-offs at 9.9 times their tender value or more; possible copies under another name or title; the award whose published figure lost its decimal point; two notices of one facilities contract; three named awards. In `value_and_copy_checks_items.csv` that award stays under the call-offs whose own value differs |
| `kind` | kind of item or row |
| `keys` | the supplier contract keys of the item |
| `records` | the records of the item |
| `pair` | the two readers' verdicts, reader 1's then reader 2's: verdict letters (as v1), or a correction a reader gave |
| `copy_pair` | the pair's verdict on being one contract |
| `value1` | reader 1's value |
| `value2` | reader 2's value |
| `same_figure` | true where the two readers gave the same figure |
| `within_1pct_not_same` | true where the readers' figures differ by under 1% |
| `dates_ok` | true unless both readers gave both dates and their starts or ends lie more than 31 days apart |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |
| `value_gbp` | the figure the two readers agreed, where the outcome is own value or corrected (empty otherwise) |
| `keep` | the record named to be kept under a copy verdict |
| `start` | start date set |
| `end` | end date set |

## `validation/two_readers/values_1bn_again_items.csv`

Six of the 19 awards above £1bn that two blind readers judged again, in five items of seven records (keys, published and remaining value).

sha256 `a398e3d316e30c7409e4eec110fbf2ed5763774a347814ff593512e53099ff2e`, 1,039 bytes, 7 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `kind` | kind of item or row |
| `record` | which record of a pair (A or B) |
| `key` | supplier contract key: batch:row |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `buyer` | buyer as published (withheld as buyer_name) |
| `lot_key` | the lot of the notice the row belongs to |
| `published_gbp` | the published value in pounds |
| `remaining_gbp` | remaining value on 31 July 2025 in pounds |

## `validation/two_readers/values_1bn_again_outcomes.csv`

Two-reader verdicts of those five items.

sha256 `c4cf6c3878c2376fecb8c3bdf0bd6e1e98b50780afc1e9d33712240bdb25d537`, 1,611 bytes, 7 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `record` | which record of a pair (A or B) |
| `key` | supplier contract key: batch:row |
| `notice` | the notice's ocid |
| `published_gbp` | the published value in pounds |
| `remaining_gbp` | remaining value on 31 July 2025 in pounds |
| `letters` | the two readers' answer letters (reader 1/reader 2) |
| `value1_gbp` | reader 1's value in pounds |
| `value2_gbp` | reader 2's value in pounds |
| `same_figure` | true where the two readers gave the same figure |
| `within_1pct_not_same` | true where the readers' figures differ by under 1% |
| `start1` | reader 1's start |
| `end1` | reader 1's end |
| `start2` | reader 2's start |
| `end2` | reader 2's end |
| `dates_within_31` | false where both readers gave an end and the two ends lie more than 31 days apart, or both gave a start and the two starts do; else true |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |
| `value_gbp` | the figure the two readers agreed (empty where the verdict gives no value) |
| `end_used` | the end applied |
| `pair_question` | the readers' answer on whether the pair is one contract |

## `validation/two_readers/possible_copy_pair_items.csv`

One pair of records judged as copies or two contracts.

sha256 `baefd77826942891b6a58c2d1f46fd98075ae41a7f6e9e8e68183718c2354a3c`, 343 bytes, 2 records

| column | meaning |
| --- | --- |
| `record` | which record of a pair (A or B) |
| `key` | supplier contract key: batch:row |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `lot_key` | the lot of the notice the row belongs to |
| `buyer_name` | buyer as published; '[name withheld: possible person]' where it may name a person (`MASKING_POLICY.md`) |

## `validation/two_readers/possible_copy_pair_outcome.json`

The verdict on that pair.

sha256 `775291f4d8067715cb71b64a15f8d89431cd36653831a52b21121d8dea1edb93`, 189 bytes

| field | meaning |
| --- | --- |
| `outcome` | the verdict applied: `two contracts`, or one contract with a kept record |
| `keep` | the kept record, A or B; empty for two contracts |
| `keys` | the two records' supplier contract keys, under A and B |
| `copy` | each reader's answer to whether the records are one contract, reader 1's then reader 2's |
| `keep_answers` | each reader's kept record, reader 1's then reader 2's; empty where a reader kept none |

## `validation/two_readers/copy_ends_items.csv`

The awards judged after the stated ends of removed copies were applied (rule 18 threshold).

sha256 `2e177868fe5bb2bd03da98fa4ba58ebbcdd38dd8fe2411e7d143990a70195bca`, 913 bytes, 5 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `kind` | kind of item or row |
| `record` | which record of a pair (A or B) |
| `key` | supplier contract key: batch:row |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `source` | publishing portal: cf (Contracts Finder), fts (Find a Tender), ted (Tenders Electronic Daily), pcs (Public Contracts Scotland), sell2wales (Sell2Wales) |
| `buyer` | buyer as published (withheld as buyer_name) |
| `lot_key` | the lot of the notice the row belongs to |
| `copies` | the supplier contract keys of the award's removed copies (';'-joined) |
| `copy_ocids` | the notices of the copies |

## `validation/two_readers/copy_ends_outcomes.csv`

Two-reader verdicts of those awards.

sha256 `54967827fb76026eb774d0a0ddc1b4ca11802c6d8ad407268e7ce5f8481c157a`, 812 bytes, 5 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `record` | which record of a pair (A or B) |
| `key` | supplier contract key: batch:row |
| `letters` | the two readers' answer letters (reader 1/reader 2) |
| `value1_gbp` | reader 1's value in pounds |
| `value2_gbp` | reader 2's value in pounds |
| `outcome` | the verdict applied (own value, ceiling, no value, copy, unclear, ...) |
| `value_gbp` | the figure the two readers agreed (empty where the verdict gives no value or removes the record as a copy) |
| `start1` | reader 1's start |
| `end1` | reader 1's end |
| `start2` | reader 2's start |
| `end2` | reader 2's end |
| `end_used` | the end applied |
| `pair_question` | the readers' answer on whether the pair is one contract |

## `validation/two_readers/transparency_and_start_outcomes.csv`

Two blind readers per notice. For rule 2 they judged whether a notice titled "Transparency Notice" holds a concluded award. For rule 3 they took the start date from notices whose text names a service start. Quotes are left out.

sha256 `65703066dbbdb20b40d50836147e14073ee5f8117bf69dbbb79754da6039d304`, 14,678 bytes, 88 records

| column | meaning |
| --- | --- |
| `item` | the check item's id |
| `part` | the rule checked: `concluded` (rule 2: whether a notice titled "Transparency Notice" holds a concluded award) or `start` (rule 3: the start date of a notice whose text names a service start) |
| `ocid` | the notice's id on its portal (the OCDS ocid; on Tenders Electronic Daily, the notice number) |
| `keys` | the supplier contract keys of the item |
| `r1` | the first reader's answer |
| `r2` | the second reader's answer |
| `agree` | true where the two readers gave the same answer, or, for a start, dates within 31 days of each other |
| `outcome` | the verdict applied: `counted` (a concluded award, counted); `current start stands`; or `out of force (start after 31 July 2025)` |
| `start` | start date set |
