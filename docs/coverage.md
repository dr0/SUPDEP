# Coverage of the reproduction

`expected_outputs/printed_figures.csv` lists 650 registered figures, one per key, each with the places where a number the paper prints is bound to its key. The script `code/reproduce.py` checks 95 of them against their registered values. It recomputes 32 of them from this repository's data files. The other 63 come from the recorded bridge (`dataset/bridge_steps.json`). The script checks that the lines add up to the best estimate and that their printed forms match, and a line the file does not hold fails its check. It also checks the 50 figures of `expected_outputs/checked_figures.csv` (33 recomputed, 17 from the recorded bridge). The paper does not print these at a place bound to their key.

Figure keys are identifiers, and their prefixes group the figures by the source they come from.

`expected_outputs/printed_numbers.csv` lists 2,122 numbers the paper prints. For each number, it gives where the number prints and the key bound to it at that place, if any. For a table cell, it also gives the table check of `code/reproduce.py` that compares it, if any. Of these, 662 are figures of the text that are bound to a key, one for each figure and place. The other 1,460 are table cells that hold a digit, each at its place in its table. Of these cells, 118 carry the key of the figure printed in them. Label cells, years, dates and cells built from data or from several figures carry none. A number up to twenty can print as a word. Numbers in the text with no key are not in the file. Among them are years, dates, section, table, rule and claim numbers, definitions, method constants, cited figures, and counts, sums and differences of figures given beside them. A figure printed again in the section where it is bound is not in the file either. Of the file's 2,122 printed numbers, `code/reproduce.py` checks 734. It recomputes 406 of them from the data files. The other 328 are taken from the recorded bridge (`dataset/bridge_steps.json`).

It also checks 8 tables and lists. Of these, 7 are tables the paper prints, Tables A.1, A.2, A.3, B.1, E.1, E.3 and E.4. The other is the list of monthly counts of Appendix A, which is in `dataset/monthly_counts.csv` and which the paper does not print. For each check, the table below gives what it compares and what it leaves out:

| check | columns compared | columns left out |
| --- | --- | --- |
| Table A.1 | portal, award months, supplier contracts in force, remaining value | the share of remaining value with a publication date from the portal |
| Table A.2 | every column, row by row | none |
| Table A.3 | every column, row by row | none |
| Table B.1 | every column, row by row | none |
| monthly counts of Appendix A | every field of `dataset/monthly_counts.csv`, row by row | none |
| Table E.1 | list status, bodies, buyer types, value per year and near a threshold, as rows in any order; the groups equal those of `dataset/footprint_groups.csv` | the supplier group, so no row is paired with its group |
| Table E.3 | the claim and the five models' columns | the expert's column |
| Table E.4 | the spread of the model ratings | models above the expert, equal and below |

Table A.1's last field is not recomputed, because it is computed from the publication-date table.

A further 29 figures of the file are checked through a table or under another key. For each, its key is bound to a table cell in `expected_outputs/printed_numbers.csv` that a table check compares, or `code/reproduce.py` checks the same computation under another key. All 29 are listed in the section "Figures checked through a table or another key". With the 95 above and the 526 below, they make the file's 650 figures.

The other 526 figures are listed below by reason, each with the places bound to its key and its printed form. Of these, 448 come from inputs that this repository does not hold. Some of them can also be counted from files of this repository. The inputs of the other 78 are files of this repository, but no script checks them by their own key. They are listed, each with its files, in the section "Figures whose inputs are in this repository". These figures were computed in the study's own environment, on the fixed inputs and the intermediate files, which are not shipped.

Tables 1, 2 and 4 are text and are not recomputed. Table 3 and Tables B.2, B.3, B.5, C.1, D.1 to D.5, E.5 and F.1 are not recomputed either, and their figures that carry a key are listed below by key. Table B.4, the list of changes to the rules, is in the paper's Supporting Information. The group counts of Table E.2 at each threshold are recomputed. Its other cells carry no key.

## Summary

| reason | figures |
| --- | --- |
| Concentration estimates in name order | 5 |
| Other concentration figures | 33 |
| Supplier failures (Section 5.5, Appendix D) | 96 |
| Decision test (Sections 4.6 and 5.4, Appendix E.6) | 60 |
| Separate implementation and comparison (Appendix F) | 42 |
| Fields filled in by a rule and publication-date classes (Section 5.3, Table 3, Appendix A) | 12 |
| Framework-flag adjustment (Section 5.1, Appendix E.5) | 24 |
| Blind checks and ratings (Sections 4.4 and 4.7, Appendices B.3, E.3 and E.4) | 17 |
| Alternatives and range (Appendix B.4) | 5 |
| Unconfirmed company numbers and profile look-ups (Appendix A) | 8 |
| Footprint figures from inputs not shipped | 9 |
| Bridge figures from per-contract lines | 2 |
| Limitations checks (Section 6.4) | 4 |
| Earlier or other pipeline frames | 4 |
| Rule-step counts from action files | 103 |
| Model agreement intervals (Section 5.3, Appendix E.3) | 5 |
| Validation sample (Appendix E.4) | 19 |
| Figures whose inputs are in this repository | 78 |
| total not recomputed | 526 |

## Figures checked through a table or another key

These figures are checked by `code/reproduce.py`, but not by their own key.

| key | printed in | printed | how it is checked |
| --- | --- | --- | --- |
| `bridge.start` | Appendix B.2; Table B.1 | £374.42bn | Table B.1's check compares this cell |
| `claim_ratings.claim1.models_sd` | Table E.4 | 0.45 | Table E.4's check compares this spread |
| `claim_ratings.claim2.models_sd` | Table E.4 | 0.45 | Table E.4's check compares this spread |
| `claim_ratings.claim3.models_sd` | Table E.4 | 0.00 | Table E.4's check compares this spread |
| `claim_ratings.claim4.models_sd` | Table E.4 | 0.45 | Table E.4's check compares this spread |
| `claim_ratings.claim5.models_sd` | Table E.4 | 0.55 | Table E.4's check compares this spread |
| `claim_ratings.claim6.models_sd` | Table E.4 | 0.55 | Table E.4's check compares this spread |
| `company_number.by_portal.cf.row_share` | Table A.3 | 23.7% | Table A.3's check compares this cell |
| `company_number.by_portal.cf.value_share` | Table A.3 | 27.4% | Table A.3's check compares this cell |
| `company_number.by_portal.fts.row_share` | Table A.3 | 11.3% | Table A.3's check compares this cell |
| `company_number.by_portal.fts.value_share` | Table A.3 | 13.5% | Table A.3's check compares this cell |
| `company_number.by_portal.pcs.row_share` | Table A.3 | 0.0% | Table A.3's check compares this cell |
| `company_number.by_portal.pcs.value_share` | Table A.3 | 0.0% | Table A.3's check compares this cell |
| `company_number.by_portal.sell2wales.row_share` | Table A.3 | 0.0% | Table A.3's check compares this cell |
| `company_number.by_portal.sell2wales.value_share` | Table A.3 | 0.0% | Table A.3's check compares this cell |
| `company_number.by_portal.ted.row_share` | Table A.3 | 1.4% | Table A.3's check compares this cell |
| `company_number.by_portal.ted.value_share` | Table A.3 | 14.7% | Table A.3's check compares this cell |
| `decision_test.eligible_groups` | Section 5.4; Appendix E.6 | 39,769 | the same computation as `consistency_checks.kappa_base.groups.N` |
| `independent.totals.mech.rows.ours` | Appendix B.2 | 377,788 | the same computation as `headline_stock.in_force.mech.rows` |
| `independent.totals.mech.value.ours` | Appendix B.2 | £438.15bn | the same computation as `headline_stock.in_force.mech.live` |
| `kappa_rows_100.line_alpha3` | Appendix C | 0.32 | the same computation as `paper.kappa_rows_point.line_alpha3` |
| `kappa_rows_100.line_alpha4` | Appendix C | 0.25 | the same computation as `paper.kappa_rows_point.line_alpha4` |
| `mech.value` | Section 5.1 | £438.15bn | the same computation as `headline_stock.in_force.mech.live` |
| `paper.cal_project.alpha_3.5.line3_used` | Section 5.1; Appendix C | 0.32 | the same computation as `kappa_checks.line.registered.alpha_3` |
| `paper.cal_project.alpha_3.5.line4_used` | Appendix C | 0.25 | the same computation as `kappa_checks.line.registered.alpha_4` |
| `paper.cal_project.alpha_3.5.n` | Appendix C | 39,769 | the same computation as `consistency_checks.kappa_base.groups.N` |
| `paper.field_share.rows` | Section 5.1 | 341,255 | the same computation as `headline_stock.in_force.best.rows` |
| `paper.footprint_groups.best` | Section 5.2; Section 5.3; Section 6.4; Section 7; Appendix E.1; Appendix E.2; Appendix E.3; Appendix F; Figure 4 | 92 | the same computation as `list_status_readers.ls_all.groups` |
| `whole_million.base_rows` | Section 6.4 | 130,000 | the same computation as `paper.kappa_rows_point.N` |

## Concentration estimates in name order

For each of these estimates of kappa over supplier groups, the resamples are drawn from the group values in the order of the group names. Group codes here are in a random order, so that a code's number does not follow the group's name. The names are not shipped, so the samples drawn here differ from those drawn for the paper. With the same code, the estimates here are other draws of the same estimator. They agree in distribution and match digit for digit only by chance.

| key | printed in | printed |
| --- | --- | --- |
| `independent.kappa.ours_mean` | Section 5.3; Appendix F | 0.82 / 0.825 |
| `independent.kappa.ours_sd` | Appendix C | 0.021 |
| `kappa_100.max` | Section 5.1; Appendix C | 0.87 |
| `kappa_100.mean` | Section 5.1; Appendix C; Appendix E.3 | 0.82 / 0.825 |
| `kappa_100.min` | Section 5.1; Appendix C | 0.77 |

## Other concentration figures

These concentration figures are not recomputed here, for one of two causes. Some are computed on frames of the pipeline other than the stock, such as the 30 alternatives and the range, which are not shipped. Others come from simulations, such as the calibration at sample size and the reference distributions, with code that is not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `concentration.m_large_sample_size` | Appendix C | 30 |
| `concentration.m_small_sample_size` | Appendix C | 1 |
| `concentration.resamples` | Appendix C | 20,000 |
| `consistency_checks.reference_distributions.lognormal_1.5.own_kappa_mean_8` | Table C.1 | 0.49 |
| `consistency_checks.reference_distributions.lognormal_2.0.own_kappa_mean_8` | Table C.1 | 0.66 |
| `consistency_checks.reference_distributions.lognormal_2.5.own_kappa_mean_8` | Appendix C; Table C.1 | 0.78 |
| `consistency_checks.reference_distributions.lognormal_3.0.own_kappa_mean_8` | Appendix C; Table C.1 | 0.86 |
| `consistency_checks.reference_distributions.pareto_2.own_kappa_mean_8` | Table C.1 | 0.49 |
| `consistency_checks.reference_distributions.pareto_3.5.own_kappa_mean_8` | Table C.1 | 0.28 |
| `consistency_checks.reference_distributions.pareto_3.own_kappa_mean_8` | Table C.1 | 0.32 |
| `consistency_checks.reference_distributions.pareto_4.own_kappa_mean_8` | Table C.1 | 0.25 |
| `consistency_checks.reference_distributions.pareto_5.own_kappa_mean_8` | Table C.1 | 0.21 |
| `consistency_checks.reference_distributions.tpareto_1.5_1e4.own_kappa_mean_8` | Table C.1 | 0.65 |
| `kappa_spread.eight_run_spread.max` | Appendix C | 0.012 |
| `kappa_spread.eight_run_spread.pareto_max` | Appendix C | 0.006 |
| `kappa_spread.eight_run_spread.pareto_plain_max` | Appendix C | 0.003 |
| `limitation_checks.kappa_variants.mean_hi` | Section 5.1; Appendix C | 0.85 |
| `limitation_checks.kappa_variants.mean_lo` | Section 5.1; Appendix C | 0.82 |
| `limitation_checks.kappa_variants.min_margin_above_alpha3` | Appendix C | 0.43 |
| `paper.cal_project.alpha_3.5.boot` | Appendix C | 200 |
| `paper.cal_project.alpha_3.5.median_estimate` | Appendix C | 0.28 |
| `paper.cal_project.alpha_3.5.own_kappa` | Appendix C | 0.28 |
| `paper.cal_project.alpha_3.5.p05_estimate` | Appendix C | 0.26 |
| `paper.cal_project.alpha_3.5.p95_estimate` | Appendix C | 0.30 |
| `paper.cal_project.alpha_3.5.reps` | Appendix C | 300 |
| `paper.cal_project.alpha_5.0.median_estimate` | Appendix C | 0.21 |
| `paper.cal_project.alpha_5.0.own_kappa` | Appendix C | 0.21 |
| `paper.cal_project.alpha_5.0.p05_estimate` | Appendix C | 0.19 |
| `paper.cal_project.alpha_5.0.p95_estimate` | Appendix C | 0.23 |
| `paper.kappa_alts_range.mean_max` | Appendix C | 0.84 |
| `paper.kappa_alts_range.mean_min` | Appendix C | 0.82 |
| `paper.kappa_alts_range.seed_max` | Appendix C | 0.90 |
| `paper.kappa_alts_range.seed_min` | Appendix C | 0.75 |

## Supplier failures (Section 5.5, Appendix D)

For ISG and Carillion the figures below are computed from the stocks on the day before each failure, which are not shipped. For NRS that stock is the shipped one. Two of NRS's 69 contracts without value are in another supplier group of that stock (G014309). Their supplier name gives the trading name after "t/a", which rule 13's name stem keeps. The case selections, the notices' publication dates, the council list and the separate implementation's figures are not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `carillion.T_census_row_97_as_pounds` | Appendix D.4 | £422.7m |
| `carillion.T_census_row_97_ecb_monthly` | Appendix D.4 | £422.5m |
| `carillion.census_row_97_award_val_total_eur` | Appendix D.4 | €1,390,624.86 |
| `carillion.census_row_97_notice_val_total_gbp` | Appendix D.4 | £1,390,624.86 |
| `carillion.link.bare_name` | Appendix D.1 | 1 |
| `carillion.link.by_name` | Section 4.3; Appendix D.1 | 8 |
| `carillion.link.cc_name` | Appendix D.1 | 2 |
| `carillion.link.ces_name` | Appendix D.1 | 4 |
| `carillion.link.cs_name` | Appendix D.1 | 1 |
| `carillion.link.other_companies` | Appendix D.1 | 2 |
| `carillion.numbers.nao_contracts_estimate` | Section 5.5 | 420 |
| `carillion.ours_T` | Appendix D.4 | £422.6m |
| `carillion.places` | Appendix D.4 | 23 |
| `carillion.rows_with_value` | Section 4.3 | 11 |
| `carillion_census.outside_main_group.cat.not_company_name_only_no_evidence.rows` | Appendix D.4 | 23 |
| `carillion_census.outside_main_group.cat.not_own_group_dated.rows` | Appendix D.4 | 4 |
| `carillion_census.outside_main_group.cat.not_own_jv_no_majority.rows` | Appendix D.4 | 3 |
| `carillion_census.outside_main_group.pfi_rows` | Appendix D.4 | 14 |
| `carillion_companies.carillion.record_with_value` | Appendix D.2 | 11 |
| `d5.company_buyers` | Appendix D.4 | 6 |
| `decision_test.nrs_rank.cautionary_rule_all_groups` | Section 5.4; Appendix E.6 | 70th |
| `decision_test.nrs_rank.highest_plausible_value_rule` | Section 5.4; Appendix E.6 | 76th |
| `decision_test.nrs_rank.value_per_year_rule` | Section 5.4; Appendix E.6 | 65th |
| `decision_test.nrs_rank_all_groups.cautionary_rule_all_groups` | Appendix E.6 | 74th |
| `decision_test.nrs_rank_all_groups.highest_plausible_value_rule` | Appendix E.6 | 80th |
| `decision_test.nrs_rank_all_groups.value_per_year_rule` | Appendix E.6 | 67th |
| `f.claim6.carillion.rel` | Appendix F | 9.6% |
| `failure_cases.carillion.high_speed_two_lots_outside_main_line` | Appendix D.4; Table D.5 | 2 / two |
| `failure_cases.carillion.main_line.contracts_without_value` | Appendix D.2; Appendix D.4 | 21 |
| `failure_cases.carillion.own_rows` | Appendix D.4 | Thirty-four |
| `failure_cases.selection.failures_considered` | Section 5.5; Appendix D.1 | 15 |
| `failure_cases.selection.failures_meeting_the_case_rule` | Section 5.5 | 3 |
| `failure_cases_full_record.alternatives_per_case` | Appendix D.2 | 18 |
| `failure_cases_full_record.companies_meeting_case_rule` | Appendix D.1 | Four |
| `failure_cases_full_record.isg.alternatives_with_value` | Appendix D.2 | 16 |
| `failure_cases_full_record.isg.contracts_tied_by_exact_legal_name` | Appendix D.1 | 6 |
| `failure_cases_full_record.isg.contracts_with_assumed_end` | Appendix D.2 | 1 |
| `failure_cases_full_record.isg.contracts_with_value_each_possible_copy_once` | Appendix D.2 | 12 |
| `failure_cases_full_record.isg.contracts_with_value` | Section 5.5; Appendix D.1; Appendix F | 13 |
| `failure_cases_full_record.isg.contracts_without_value_dated_on_failure_day` | Appendix D.2 | One |
| `failure_cases_full_record.isg.contracts_without_value` | Appendix D.2 | 36 |
| `failure_cases_full_record.isg.possible_copy_pair_contracts` | Appendix D.2 | two |
| `failure_cases_full_record.isg.remaining_value_each_possible_copy_once` | Appendix D.2 | £179.0m |
| `failure_cases_full_record.isg.remaining_value` | Section 5.5; Appendix F | £194.6m |
| `failure_cases_full_record.nrs.contracts_tied_by_legal_name_nottingham_rehab` | Appendix D.1 | 17 |
| `failure_cases_full_record.nrs.contracts_tied_by_legal_name_nrs_healthcare_limited` | Appendix D.1 | 1 |
| `failure_cases_full_record.nrs.contracts_tied_by_name` | Section 4.3; Appendix D.1 | 26 |
| `failure_cases_full_record.nrs.contracts_tied_by_trading_name` | Appendix D.1 | 8 |
| `failure_cases_full_record.nrs.contracts_with_assumed_end` | Appendix D.2 | 6 |
| `failure_cases_full_record.nrs.contracts_with_value_each_possible_copy_once` | Appendix D.2 | 29 |
| `failure_cases_full_record.nrs.contracts_with_value` | Section 4.3; Section 5.5; Appendix D.1 | 31 |
| `failure_cases_full_record.nrs.contracts_without_value` | Appendix D.2 | 69 |
| `failure_cases_full_record.nrs.herefordshire_share_of_remaining_value` | Section 5.5 | 2.0% |
| `failure_cases_full_record.nrs.outside_case_record_remaining_value` | Section 5.5; Appendix D.3 | £7.2m |
| `failure_cases_full_record.nrs.outside_case_records_with_value` | Section 5.5 | one |
| `failure_cases_full_record.nrs.possible_copy_pairs` | Appendix D.2 | Two |
| `failure_cases_full_record.nrs.remaining_value_each_possible_copy_once` | Appendix D.2 | £387.3m |
| `failure_cases_full_record.nrs.remaining_value_tied_by_trading_name` | Appendix D.1 | £278.7m |
| `failure_cases_full_record.nrs.remaining_value` | Section 5.5; Appendix F | £443.4m |
| `hidden_share_bounds.alternatives.default_ends` | Appendix D.2 | three |
| `hidden_share_bounds.alternatives.treatments_census_copies` | Appendix D.2 | one |
| `hidden_share_bounds.alternatives.treatments_of_copies` | Appendix D.2 | six |
| `hidden_share_bounds.alternatives.treatments_of_the_method_section` | Appendix D.2 | five |
| `hidden_share_bounds.carillion.alternatives_computed` | Appendix D.2 | 9 |
| `hidden_share_bounds.carillion.strict_upper_max_over_alternatives` | Appendix D.2 | 0 |
| `hidden_share_bounds.isg.strict_ell` | Appendix D.2 | 0 |
| `hidden_share_bounds.isg.strict_upper` | Section 5.5 | 0 |
| `hidden_share_bounds.nrs.strict_lower_max_over_alternatives` | Appendix D.2 | 0 |
| `hidden_share_bounds.nrs.strict_u_gbp` | Appendix D.2 | £45,993 |
| `hidden_share_bounds.nrs.strict_upper` | Section 5.5; Appendix D.2; Appendix E.3 | 0.01% |
| `hidden_share_bounds.nrs.upper_bound_inclusive_rule` | Appendix D.2 | 0 |
| `hidden_share_bounds.nrs.upper_bound_strict_rule` | Appendix D.2 | 0.01% |
| `independent.claim6.carillion.census_rows` | Appendix D.4 | 78 |
| `independent.claim6.carillion.not_own_rows` | Appendix D.4 | 44 |
| `independent.claim6.carillion.ours_T` | Section 5.5; Appendix F; Table D.2 | £422.5m |
| `independent.claim6.carillion.theirs_T` | Appendix F | £385.6m |
| `independent.claim6.isg.theirs_T` | Appendix F | £45,863 |
| `nrs.main.bodies` | Appendix E.1 | 23 |
| `nrs.main.value_per_year` | Appendix E.1 | £201.2m |
| `nrs_case.hereford.awards` | Section 5.5 | Two |
| `nrs_case.late_value_with_records_outside_case_gbp` | Appendix D.3 | 0 |
| `nrs_councils.confirmed` | Section 5.5; Appendix D.3 | 38 |
| `nrs_councils.probable` | Appendix D.3 | 1 |
| `nrs_councils.resolved_by_wider_match` | Section 5.5 | 6 |
| `nrs_councils.strict_not_found` | Section 5.5 | 10 |
| `nrs_councils.strict_own_contract` | Section 5.5; Appendix E.3 | 10 |
| `nrs_councils.uncertain` | Appendix D.3 | 4 |
| `nrs_councils.wider_own_contract` | Section 5.5 | 16 |
| `nrs_councils_ambiguous` | Section 5.5 | 17 |
| `nrsref.spot_checked` | Section 5.5; Appendix D.3 | 16 |
| `paper.nrs_councils_consortium` | Section 5.5 | 6 |
| `paper.nrs_councils_listed` | Section 5.5; Appendix D.3; Appendix E.3; Table D.3 | 43 |
| `rule_texts.rule10.isg_group_published_end` | Appendix B.1 | 11 |
| `rule_texts.rule10.isg_group_records_with_value` | Appendix B.1 | 12 |
| `rule_texts.rule10.isg_group_value_gbp` | Appendix B.1 | £96.2m |
| `table_d2.carillion.rows_with_value` | Section 5.5; Appendix D.4; Table D.2 | 11 |

## Decision test (Sections 4.6 and 5.4, Appendix E.6)

Computed on the 30 alternatives' group tables, the ratings and the test's classes of single contracts, which are not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `a.added_group.p75_award.remaining` | Appendix E.6 | £23.0m |
| `a.added_group.p75_award.value` | Section 5.4; Appendix E.6 | £11.05bn |
| `a.added_group.value_per_year_high` | Appendix E.6 | £2.81bn |
| `a.selection_differences.main_grid.n_10.groups_1` | Section 5.4; Appendix E.6 | 729 |
| `a.selection_differences.main_grid.n_10.groups_2` | Section 5.4; Appendix E.6 | 1,458 |
| `a.selection_differences.main_grid.n_20.groups_1` | Appendix E.6 | 4,374 |
| `a.selection_differences.main_grid.n_20.groups_2` | Appendix E.6 | 729 |
| `a.selection_differences.main_grid.n_20.groups_3` | Appendix E.6 | 1,458 |
| `a.selection_range.no_iv_grid.n_10.max_groups` | Appendix E.6 | 6 |
| `a.selection_range.no_iv_grid.n_10.min_groups` | Appendix E.6 | 1 |
| `a.selection_range.no_iv_grid.n_20.max_groups` | Appendix E.6 | 9 |
| `a.selection_range.no_iv_grid.n_20.min_groups` | Appendix E.6 | 5 |
| `decision_test.grid.cells_differing` | Section 5.4; Appendix E.6 | 2,187 |
| `decision_test.grid.cells` | Section 5.4; Appendix E.6 | 6,561 |
| `decision_test.grid.strong_level_1` | Appendix E.6 | 5% |
| `decision_test.grid.strong_level_2` | Appendix E.6 | 10% |
| `decision_test.grid.strong_level_3` | Appendix E.6 | 20% |
| `decision_test.main.class.medium` | Section 5.4; Appendix E.6 | 495 |
| `decision_test.main.class.strong` | Section 5.4; Appendix E.6 | 2,437 |
| `decision_test.main.class.weak` | Section 5.4; Appendix E.6 | 36,833 |
| `decision_test.main.n_10.m_2n.r3_not_in_r1` | Section 5.4 | one |
| `decision_test.main.n_10.m_all.value_added_vs_r1` | Appendix E.6 | £1,522 |
| `decision_test.main.n_10.m_all.value_removed_vs_r1` | Appendix E.6 | £0.63bn |
| `decision_test.main.n_20.m_2n.r3_not_in_r1` | Section 5.4 | four |
| `decision_test.main.n_20.m_2n.r3_not_in_r2` | Section 5.4 | one |
| `decision_test.main.n_20.m_all.value_added_vs_r1` | Appendix E.6 | £1.29bn |
| `decision_test.main.n_20.m_all.value_added_vs_r2` | Appendix E.6 | £531.7m |
| `decision_test.main.n_20.m_all.value_removed_vs_r1` | Appendix E.6 | £2.16bn |
| `decision_test.main.n_20.m_all.value_removed_vs_r2` | Appendix E.6 | £603.4m |
| `decision_test.main_strong_cutoff.link_value` | Appendix E.6 | 5% |
| `decision_test.main_strong_cutoff.three_components` | Appendix E.6 | 10% |
| `decision_test.material.n_10.m_2n.class.weak` | Section 5.4; Section 6.1; Appendix E.6 | 19 |
| `decision_test.material.n_10.m_2n.groups` | Section 5.4; Appendix E.6 | 20 |
| `decision_test.material.n_10.m_2n.size` | Section 6.1 | 20 |
| `decision_test.material.n_20.m_2n.class.weak` | Section 5.4; Appendix E.6 | 39 |
| `decision_test.material.n_20.m_2n.groups` | Section 5.4; Appendix E.6 | 40 |
| `decision_test.no_iv.grid.cells` | Appendix E.6 | 729 |
| `decision_test.no_iv.main.class.medium` | Section 5.4; Appendix E.6 | 3,542 |
| `decision_test.no_iv.main.class.strong` | Section 5.4; Appendix E.6 | 20,615 |
| `decision_test.no_iv.main.class.weak` | Section 5.4; Appendix E.6 | 15,608 |
| `decision_test.no_iv.n_10.m_2n.mat_class.medium` | Appendix E.6 | 10 |
| `decision_test.no_iv.n_10.m_2n.mat_class.strong` | Appendix E.6 | 6 |
| `decision_test.no_iv.n_10.m_2n.mat_class.weak` | Appendix E.6 | 4 |
| `decision_test.no_iv.n_10.m_2n.vs_R2.n_added` | Section 5.4; Section 6.3; Section 7; Appendix E.6 | 3 |
| `decision_test.no_iv.n_20.m_2n.mat_class.medium` | Appendix E.6 | 17 |
| `decision_test.no_iv.n_20.m_2n.mat_class.strong` | Appendix E.6 | 14 |
| `decision_test.no_iv.n_20.m_2n.mat_class.weak` | Appendix E.6 | 9 |
| `decision_test.no_iv.n_20.m_2n.vs_R2.n_added` | Section 5.4; Appendix E.6 | 6 |
| `decision_test.nrs_rank.groups_known_by_day_before_inclusive_rule` | Appendix E.6 | 37,831 |
| `decision_test.nrs_rank.groups_known_by_day_before_strict_rule` | Appendix E.6 | 37,534 |
| `decision_test.selection_size_large` | Appendix E.6 | 20 |
| `decision_test.selection_size_small` | Appendix E.6 | 10 |
| `decision_test.top_group.rank_highest_plausible_value_rule` | Appendix E.6 | 4th |
| `decision_test.top_group.value_high_gbp` | Appendix E.6 | £1.06bn |
| `decision_test.without_identifier.r3_vs_r2_selection_10_stated` | Appendix E.6 | 3 |
| `decision_test.without_identifier.r3_vs_r2_selection_20_registered` | Appendix E.6 | 6 |
| `decision_test.without_identifier.r3_vs_r2_selection_20_stated` | Appendix E.6 | 7 |
| `decision_test.wording.live_rows_dated_control` | Section 5.4 | 394 |
| `stated_ends.counted_missing_end.contracts` | Appendix E.6 | 691 |
| `stated_ends.counted_missing_end.value_gbp` | Appendix E.6 | £8.45bn |

## Separate implementation and comparison (Appendix F)

Computed from the implementation's own records and the comparison tables, which are not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `abs.framework_values_kept` | Section 5.3 | £52.96bn |
| `abs.independent.cause.best.row_match_total` | Section 5.3; Appendix F | £10.32bn |
| `abs.independent.totals.best.diff_share` | Section 5.3; Appendix F | 4.4% |
| `comparison.cause.census_place_two_verdicts` | Table F.1 | −£115.2m |
| `comparison.cause.earlier_notice_end` | Table F.1 | −£23.3m |
| `comparison.cause.euro` | Table F.1 | −£138.5m |
| `comparison.cause.modifications` | Table F.1 | +£347.5m |
| `comparison.cause.one_side_rows_net` | Section 5.3 | £29.39bn |
| `comparison.cause.regives` | Table F.1 | +£3.25bn |
| `comparison.cause.restore_step` | Table F.1 | +£4.71bn |
| `comparison.cause.vat` | Table F.1 | +£165.8m |
| `f1.a_later_modification_giving_back_a_value_that_the_judged_cor.contracts` | Table F.1 | 2 |
| `f1.ends_taken_from_earlier_notices.contracts` | Table F.1 | 215 |
| `f1.euro_conversion.contracts` | Table F.1 | 91 |
| `f1.large_values_the_readers_judged_the_contract_s_own_but_our_r.contracts` | Table F.1 | 20 |
| `f1.modifications_not_traced.contracts` | Table F.1 | 23 |
| `f1.one_framework_place_carrying_two_verdicts.contracts` | Table F.1 | 14 |
| `f1.other_matched_supplier_contracts.contracts` | Table F.1 | 3,825 |
| `f1.shared_values_counted_across_the_whole_procedure_which_the_s.contracts` | Table F.1 | 2,066 |
| `f1.supplier_contracts_held_by_one_side_alone_net.contracts` | Table F.1 | 11,701 |
| `f1.values_our_rules_keep_that_the_specification_removed_as_fram.contracts` | Table F.1 | 16,464 |
| `f1.values_with_vat.contracts` | Table F.1 | 1,152 |
| `independent.cause.best.copy_keeper.gbp_about` | Appendix F | −£85.7m |
| `independent.cause.best.id_wording_gap.gbp` | Appendix F | £140,556 |
| `independent.cause.best.row_match_total` | Table F.1 | −£10.32bn |
| `independent.cause.best.rule12_identical_earlier_notice.gbp` | Appendix F | £273.9m |
| `independent.cause.best.rule12_identical_earlier_notice.rows` | Appendix F | 886 |
| `independent.cause.best.value_kept.gbp` | Table F.1 | −£52.96bn |
| `independent.cause.mech.fts2122_default_end_cells.gbp` | Appendix F | +£14.68bn |
| `independent.claim2.theirs` | Section 5.3; Appendix F | 58 |
| `independent.claim6.nrs.theirs_T` | Appendix F | £252.5m |
| `independent.compared_stock.mech.value.ours` | Appendix F | £254.52bn |
| `independent.input_check.checksum_files` | Appendix F | 20,110 |
| `independent.input_check.inputs_n` | Appendix F | 2,845 |
| `independent.kappa.series_n` | Appendix F | 60 |
| `independent.kappa.theirs_N` | Appendix F | 41,562 |
| `independent.kappa.theirs_headline` | Section 5.3; Appendix F | 0.78 / 0.783 |
| `independent.totals.best.value.theirs` | Appendix F | £222.22bn |
| `independent.totals.mech.value.theirs` | Appendix F | £447.31bn |
| `separate_implementation.nrs.contracts_with_stock_dates` | Appendix F | two |
| `separate_implementation.nrs.contracts_without_value_on_its_side` | Appendix F | Three |
| `separate_implementation.nrs.our_total_above_theirs` | Appendix F | 75.6% |

## Fields filled in by a rule and publication-date classes (Section 5.3, Table 3, Appendix A)

They are computed from per-contract field flags and the publication-date table. In the shipped stock, whether a group was set from a name is masked, and there is no date-class field.

| key | printed in | printed |
| --- | --- | --- |
| `assumption_share.any_flag.value_share` | Section 5.3; Appendix E.3 | 89.8% |
| `assumption_share.group_by_name_stem.sole_value_share` | Section 5.3 | 64.7% |
| `dates.class.month_end.rows` | Appendix A | 10,283 |
| `dates.class.month_end.share` | Appendix A | 0.6% |
| `dates.class.not_from_source.rows` | Appendix A | 24 |
| `dates.class.not_from_source.share` | Appendix A | 0.013% |
| `dates.class.rule_based.rows` | Appendix A | 4,618 |
| `dates.class.rule_based.share` | Appendix A | 1.1% |
| `dates.class.source.rows` | Appendix A | 326,330 |
| `dates.class.source.share` | Section 5.3; Appendix A | 98.3% |
| `paper.assumption_share_inferred_date.best` | Section 5.3 | 1.7% |
| `paper.assumption_share_stem_value.best` | Section 5.3; Section 5.4 | 86.6% |

## Framework-flag adjustment (Section 5.1, Appendix E.5)

Computed from the blind sample's verdicts and the class of flagged contracts, which is not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `adjusted_headline.value_hi` | Section 5.1; Appendix E.5 | £229.77bn |
| `adjusted_headline.value_lo` | Section 5.1; Appendix E.5 | £228.29bn |
| `adjusted_headline.value` | Section 5.1; Appendix E.5 | £228.98bn |
| `framework_flag.draws.left` | Appendix E.5 | 26 |
| `framework_flag.draws.partly` | Appendix E.5 | 7 |
| `framework_flag.draws.still_in` | Appendix E.5 | 27 |
| `framework_flag.sample_n` | Appendix E.5; Table B.2 | 60 |
| `framework_flag_a.population.rows` | Appendix E.5 | 1,672 |
| `framework_flag_a.population.value` | Appendix E.5 | £5.94bn |
| `framework_flag_b.population.rows` | Section 5.1 | 1,672 |
| `framework_flag_ceiling_adjustment.value_hi` | Section 5.1; Appendix E.5 | £4.26bn |
| `framework_flag_ceiling_adjustment.value_lo` | Section 5.1; Appendix E.5 | £2.77bn |
| `framework_flag_ceiling_adjustment.value` | Section 5.1; Appendix E.5 | £3.56bn |
| `framework_flag_check.agreement_rows` | Appendix E.5 | 55 |
| `framework_flag_check.ceiling_share_hi` | Appendix E.5 | 0.72 |
| `framework_flag_check.ceiling_share_lo` | Appendix E.5 | 0.47 |
| `framework_flag_check.ceiling_share` | Appendix E.5 | 0.60 |
| `framework_flag_check.combined.cannot_tell` | Appendix E.5 | 6 |
| `framework_flag_check.combined.ceiling` | Section 5.1; Appendix E.5 | 36 |
| `framework_flag_check.combined.own` | Appendix E.5 | 18 |
| `framework_flag_check.frame_rows` | Appendix E.5 | 5,521 |
| `framework_flag_check.frame_value` | Appendix E.5 | £11.98bn |
| `framework_flags.not_clear_counted_as_ceilings.gbp` | Appendix E.5 | £4.16bn |
| `framework_flags.not_clear_counted_as_ceilings.share` | Appendix E.5 | 0.70 |

## Blind checks and ratings (Sections 4.4 and 4.7, Appendices B.3, E.3 and E.4)

Counts of readers' verdicts, computed from the judged sheets, sealed keys and notes of the checks, which are not shipped. The list-status verdicts of the two blind readers on 57 of the 71 groups are withheld, because their reasons name other companies. The readers are language-model readers (Claude Opus 5.5). The folder validation/ holds other verdict tables and the model ratings.

| key | printed in | printed |
| --- | --- | --- |
| `b2.two_readers_cannot_tell_both` | Section 5.2 | 2 |
| `best.census_corr.check_60.all.corrected_right` | Appendix B.1 | 54 |
| `best.census_corr.check_60.all.n` | Appendix B.1; Table B.2 | 60 |
| `blind_checks.change_history.readers` | Appendix B.3 | Ten |
| `blind_checks.change_history.records` | Appendix B.3 | seven |
| `blind_checks.rule13_name_alone.disagreed` | Section 6.4 | 2 |
| `census.ceiling.n_awards` | Table B.2 | 10 |
| `census.notice_vs_record.unblind.buyer.differing_pairs` | Table B.2 | 7 |
| `census.notice_vs_record.unblind.start.differing_pairs` | Table B.2 | 58 |
| `check.framework_sign_check.framework_place` | Appendix B.1 | 53 |
| `check.framework_sign_check.sample_n` | Appendix B.1 | 60 |
| `group_match_check.agreed_same_group` | Section 6.4 | 53 |
| `list_status_readers.two_blind_readers` | Section 4.4 | 71 |
| `list_status_readers.two_readers_on_a_list` | Section 4.4 | 5 |
| `readers.defence_pages` | Appendix B.1 | 12 |
| `readers.other_pages` | Appendix B.1 | 8 |
| `readers.other_showing_data_value` | Appendix B.1 | 7 |

## Alternatives and range (Appendix B.4)

Computed on the 30 alternative stocks and the top of the range, which are not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `measures.coverage.range.rows` | Appendix B.2 | 305 |
| `paper.end_alt_high_total.best` | Section 5.1; Appendix E.3 | £243.98bn |
| `paper.end_alt_low_total.best` | Section 5.1; Appendix E.3 | £212.17bn |
| `range.placeholder_rows` | Appendix B.2 | 35 |
| `range.top` | Appendix B.2 | £405.56bn |

## Unconfirmed company numbers and profile look-ups (Appendix A)

They are computed from the Companies House profiles, which are not redistributed, or set in the pipeline's name match, whose code is not in this release.

| key | printed in | printed |
| --- | --- | --- |
| `paper.company_number.dated_ownership.rows` | Section 6.4; Appendix B.1 | 810 |
| `paper.company_number.dated_ownership.value_share` | Section 6.4; Appendix B.1 | 6.1% |
| `rule_texts.appendix_a.near_ratio` | Appendix A | 0.85 |
| `unconfirmed_valid.n` | Appendix A | 7,181 |
| `unconfirmed_valid.not_looked_up.n` | Appendix A | 5,864 |
| `unconfirmed_valid.share_of_stock_live` | Appendix A | 2.4% |
| `upper_bound.confirmed_row_share` | Appendix A | 14.0% |
| `upper_bound.confirmed_value_share` | Appendix A | 21.7% |

## Footprint figures from inputs not shipped

They are computed from inputs beyond the shipped footprint table (bodies that buy for others, publication dates per group, and the list status of groups outside Table E.1).

| key | printed in | printed |
| --- | --- | --- |
| `f.claim2.merged.common_other` | Appendix F | 16 |
| `f.claim2.merged.common_same_status` | Appendix F | 37 |
| `f.claim2.merged.common` | Section 5.3; Section 6.4; Appendix F | 53 |
| `f.claim2.merged.only_ours` | Appendix F | 39 |
| `f.claim2.merged.only_theirs` | Appendix F | four |
| `f.claim2.merged.theirs_groups_merged` | Section 5.3; Appendix F | 57 |
| `footprint.after_stock_date_left_out.groups` | Section 5.2 | 89 |
| `strict.of_92_keep_footprint.on_neither` | Section 5.2; Appendix E.2 | 11 |
| `strict.of_92_keep_footprint` | Section 5.2; Appendix E.2 | 27 |

## Bridge figures from per-contract lines

Computed from the per-contract lines (the lines of other frames, the no-value lines), which are not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `bridge.rule18_largest_not_buyer_payment.rows_out` | Appendix B.2 | one |
| `rule4.defence.bridge_rows_touched` | Section 5.3; Appendix B.1 | 106 |

## Limitations checks (Section 6.4)

Computed on the pipeline's frame and the notices' text, which are not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `limitation_checks.cf_identical.all.surplus_gbp` | Appendix B.1 | £425.6m |
| `limitation_checks.cpv_45.share_pct` | Section 6.4 | 18.5% |
| `limitation_checks.round.to_1m.row_share_pct` | Section 6.4 | 2.8% |
| `limitation_checks.round.to_1m.value_share_pct` | Section 6.4 | 44.3% |

## Earlier or other pipeline frames

Computed on frames of the pipeline that are not shipped. These are the mechanical frame by source, the stock as published by the stock date, earlier frames and the earlier stock the raters saw.

| key | printed in | printed |
| --- | --- | --- |
| `frame_checks.derived.case_by_case_copies.n` | Table B.2 | 35 |
| `measures.data_check.classA.contracts` | Appendix A | 130 |
| `measures.data_check.classA.remaining_median` | Appendix A | £8.2m |
| `rating_sheet.figures` | Appendix E.3 | 44 |

## Rule-step counts from action files

Recorded by the steps (copies, identical records, public bodies, call-offs, buyers, notices) from per-contract action files and frames that are not shipped.

| key | printed in | printed |
| --- | --- | --- |
| `b5.EARLY.read_n` | Table B.5 | 19 |
| `b5.EARLY.surplus_gbp` | Appendix B.1 | £25.8m |
| `b5.SWT.id_n` | Table B.5 | 551 |
| `b5.SWT.id_of` | Table B.5 | 744 |
| `b5.SWT.note.ref_same_group_value_gbp` | Table B.5 | £58.9m |
| `b5.SWT.note.ref_same_group_value_records` | Table B.5 | 15 |
| `b5.SWX.read_n` | Table B.5 | 18 |
| `b5.other_name_copies_kept.pairs` | Appendix B.1 | 391 |
| `b5.other_name_copies_kept.records` | Appendix B.1 | 738 |
| `calloff.moved_hi` | Appendix B.1 | £4.17bn |
| `calloff.moved_lo` | Appendix B.1 | £0.74bn |
| `calloff.moved` | Appendix B.1 | £2.26bn |
| `calloff.share_hi` | Appendix B.1 | 13.5% |
| `calloff.share_lo` | Appendix B.1 | 2.4% |
| `calloff.staffing_remaining` | Appendix B.1 | £1.93bn |
| `carillion_companies.ces.remaining_2018_01_14` | Appendix D.1 | £342.2m |
| `carillion_companies.ch_03858865.order_days_after_failure` | Appendix D.1 | 10 |
| `carillion_t.pounds_n` | Appendix D.4 | Two |
| `case_and_rule_figures.rule7.differ_only_known_date` | Appendix B.1 | 125 |
| `case_and_rule_figures.rule7.differ_stock_fields_but_flags` | Appendix B.1 | 222 |
| `case_and_rule_figures.rule7.identical_all_stock_fields_but_flags` | Appendix B.1 | 1,065 |
| `case_and_rule_figures.rule7.lines` | Appendix B.1 | 1,287 |
| `case_and_rule_figures.rule7.within_flag` | Appendix B.1 | 796 |
| `comparison.appf.fts2023_ends_abs` | Appendix F | £1.54bn |
| `comparison.appf.one_side_abs` | Appendix F | £4.71bn |
| `consistency_checks.net_amount.pa_rows_stock_value_is_net_over_integer` | Appendix B.3 | 286 |
| `consistency_checks.net_amount.pa_rows_value_and_net` | Appendix B.3 | 293 |
| `consistency_checks.terminations.stock_rows_term_date_on_or_before_asof` | Appendix B.3 | 7 |
| `consistency_checks.terminations.stock_rows_term_date` | Appendix B.3 | 172 |
| `cutoff.cf_gap.bound_missing_gbp` | Section 4.1; Appendix A | £18.61bn |
| `dedupe_check.within.pairs` | Appendix B.1; Table B.2 | 60 |
| `dedupe_check.within.same` | Appendix B.1 | 54 |
| `dedupe_check.within.separate` | Appendix B.1 | 6 |
| `drawn_pages.rule4.other_pages_not_data_value` | Appendix B.1 | 1 |
| `group_match_check.agreed_cannot_tell` | Section 6.4 | 5 |
| `group_match_check.items` | Section 6.4 | 60 |
| `grouping.dated_control_groups` | Appendix B.1 | 11 |
| `grouping.split_share` | Appendix B.1 | 0.1% |
| `identical_records.back_n` | Appendix B.1 | 44 |
| `largest_awards.p75_only_1bn` | Appendix B.1 | one |
| `measures.coverage.rule15.suppliers` | Appendix B.1 | 14 |
| `measures.framework_rule.buyer_type_changes.type_differs` | Appendix B.1 | 1,513 |
| `measures.framework_rule.joint_venture_split.records` | Appendix B.1 | 1,352 |
| `measures.framework_rule.joint_venture_split.remaining` | Appendix B.1 | £1.28bn |
| `measures_rest.a.awards_at_1bn.records_differing` | Appendix B.1 | 316 |
| `measures_rest.a.repeated_values.value_moved` | Appendix B.1 | £2.03bn |
| `measures_rest.c.cf_award_months.cf_award_month_after_publication_month` | Appendix A | 4,014 |
| `measures_rest.c.cf_award_months.cf_award_month_before_publication_month` | Appendix A | 11,208 |
| `named.atos_nest.remaining` | Appendix B.1 | £827m |
| `named.boxer_occar.remaining` | Appendix B.1 | £7.10bn |
| `named.boxer_occar.value` | Appendix B.1 | £11.5bn |
| `named.gxo_scc.value` | Appendix B.1 | £4.2bn |
| `nrs_councils.hereford_pair.remaining_2025_07_31` | Section 5.5 | £9.1m |
| `paper.catchup_day_zero.best.date_rule_inclusive` | Section 5.5; Appendix B.4 | 96.0% |
| `paper.catchup_day_zero.best.date_rule_strict` | Section 5.5; Appendix B.4 | 95.4% |
| `paper.catchup_one_year.best.date_rule_inclusive` | Section 5.5; Appendix B.4 | 98.7% |
| `paper.catchup_one_year.best.date_rule_strict` | Section 5.5; Appendix B.4 | 98.1% |
| `placement.footprint.groups_all_30_alternatives` | Section 5.2 | 110 |
| `placement.repeated_values_check.n` | Appendix B.1 | 60 |
| `placement.repeated_values_check.same` | Appendix B.1 | 38 |
| `removal_after.earlier_notice_candidates` | Appendix B.1 | 21 |
| `rule2.rows` | Appendix B.1 | 8,454 |
| `rule2.utilities.remaining` | Appendix B.1 | £3.03bn |
| `rule7.sample.separate_value_gbp` | Appendix B.1 | £3,685 |
| `rule7.sample.value_gbp` | Appendix B.1 | £301m |
| `rule_texts.appendix_a.cf_known_after_earliest` | Appendix A | 10 |
| `rule_texts.appendix_a.first_part_unconfirmed` | Appendix A | 262 |
| `rule_texts.appendix_a.fts_notices_before_2024` | Appendix A | four |
| `rule_texts.appendix_a.near_numbers` | Appendix A | 290 |
| `rule_texts.appendix_a.near_records` | Appendix A | 404 |
| `rule_texts.decision_test.unclassified_groups` | Section 5.4; Appendix E.6 | 4 |
| `rule_texts.errors.went_entering_rows_not_classA` | Appendix A | 4,378 |
| `rule_texts.errors.went_entering_rows` | Appendix A | 4,508 |
| `rule_texts.errors.went_minus_stock_rows` | Appendix A | 4,479 |
| `rule_texts.inclusive_one_day_brackets` | Section 4.3; Appendix B.1 | 24 |
| `rule_texts.rule12.agents` | Appendix B.1 | 10 |
| `rule_texts.rule12.pairs_spelling_value` | Appendix B.1 | £14.4m |
| `rule_texts.rule12.pairs_spelling` | Appendix B.1; Appendix B.3; Appendix B.6 | 19 |
| `rule_texts.rule13.groups_unchecked_share` | Appendix B.1 | 7.3% |
| `rule_texts.rule13.groups_unchecked` | Appendix B.1 | 30 |
| `rule_texts.rule13.listed_entry_notices_beside_member` | Appendix B.1 | 4 |
| `rule_texts.rule14.central_list` | Appendix B.1 | 14 |
| `rule_texts.rule14.replacements_that_are_contract_titles` | Appendix B.1 | 4 |
| `rule_texts.rule15.university_contracts` | Appendix B.1 | 11 |
| `rule_texts.rule15.university_value` | Appendix B.1 | £12.4m |
| `rule_texts.rule17.petition_date_companies` | Appendix B.1 | two |
| `rule_texts.rule18.awards_published_1bn_no_two` | Appendix B.1 | Two / two |
| `rule_texts.rule18.band_frame` | Appendix B.1 | 333 |
| `rule_texts.rule18.judged_award_copies_kept` | Appendix B.1; Appendix B.2 | 9 |
| `rule_texts.rule18.verdicts_rule10_later_notice` | Appendix B.1 | 3 |
| `rule_texts.rule18.verdicts_rule4_defence` | Appendix B.1 | 3 |
| `rule_texts.rule19.alias_not_shown` | Appendix B.1 | 2 |
| `rule_texts.rule19.alias_numbers` | Appendix B.1 | 107 |
| `rule_texts.rule19.alias_owned` | Appendix B.1 | 95 |
| `rule_texts.rule19.alias_sold_or_dissolved` | Appendix B.1 | 10 |
| `rule_texts.rule2.no_value_transparency` | Appendix B.1 | 476 |
| `rule_texts.went_entered_rows_taken_out_again` | Appendix A | 29 |
| `single_company_groups.single_entity_groups` | Appendix E.6 | 35,748 |
| `single_company_groups.single_entity_score_1` | Appendix E.6 | 31,899 |
| `strict.passing.on_neither` | Appendix E.2 | 12 |
| `strict.passing` | Appendix E.2 | 28 |
| `table_d4.contracts` | Appendix D.1 | 11 |
| `verdicts.random_check_100m.changed` | Appendix B.1 | 11 |

## Model agreement intervals (Section 5.3, Appendix E.3)

These are the bootstrap intervals of the five models' agreement (Gwet's AC2) and their number of resamples. The models' answers are in `validation/ratings/`, but the bootstrap's code and seed are not, so these figures are not recomputed here.

| key | printed in | printed |
| --- | --- | --- |
| `claim_ratings.ac2.linear_hi` | Appendix E.3 | 0.810 |
| `claim_ratings.ac2.linear_lo` | Appendix E.3 | 0.490 |
| `claim_ratings.ac2.quadratic_hi` | Section 5.3; Appendix E.3 | 0.90 / 0.896 |
| `claim_ratings.ac2.quadratic_lo` | Section 5.3; Appendix E.3 | 0.68 / 0.679 |
| `claim_ratings.ac2.resamples` | Appendix E.3 | 10,000 |

## Validation sample (Appendix E.4)

Computed from the 14 supplier contracts of the validation sample of Appendix E.4 and their checks, which are not in this repository.

| key | printed in | printed |
| --- | --- | --- |
| `b.validation_share.1_of_14.exact_95_lower` | Section 5.3; Appendix E.4 | 0.2% |
| `b.validation_share.1_of_14.exact_95_upper` | Section 5.3; Appendix E.4 | 33.9% |
| `b.validation_share.2_of_14.exact_95_lower` | Appendix E.4 | 1.8% |
| `b.validation_share.2_of_14.exact_95_upper` | Appendix E.4 | 42.8% |
| `limitation_checks.sample.row_10.ratio` | Section 6.4; Appendix E.4 | 1.8 |
| `limitation_checks.sample.row_14.max_overstatement_gbp` | Section 6.4 | £949m |
| `limitation_checks.sample.row_8.remaining_gbp` | Section 6.4 | £1.26bn |
| `validation.binomial_interval_level` | Section 5.3; Appendix E.4 | 95% |
| `validation.bootstrap.resamples` | Appendix E.4 | 10,000 |
| `validation.dps_reading.changed_among_14` | Appendix E.4 | one |
| `validation.dps_reading.share` | Appendix E.4 | 14.3% |
| `validation.main.ht_share` | Appendix E.4 | 7.3% |
| `validation.main.rows_differing` | Section 5.3; Appendix E.4 | 1 / one / One |
| `validation.main.share_hi` | Section 5.3; Appendix E.4 | 21.4% |
| `validation.main.share_lo` | Section 5.3; Appendix E.4 | 0% |
| `validation.main.share` | Section 5.3; Appendix E.4 | 7.1% |
| `validation.n_rows` | Section 4.7; Section 5.3; Appendix E.4 | 14 |
| `validation.rows` | Appendix E.4 | 26 |
| `validation.stock_date_among_14` | Appendix E.4 | 3 |

## Figures whose inputs are in this repository

The inputs of these figures are files of this repository, but no script checks them by their own key. The files of each figure are named beside it.

| key | printed in | printed | inputs |
| --- | --- | --- | --- |
| `assumption_share.default_end.value_share` | Section 5.3 | 16.0% | `dataset/stated_ends.csv`, `dataset/supplier_contracts.parquet` |
| `b2.nv_lines.lines` | Appendix B.2 | seven | `expected_outputs/table_B1.csv`, `dataset/bridge_steps.json` |
| `b2.nv_lines.rows` | Appendix B.2 | 65 | `expected_outputs/table_B1.csv`, `dataset/bridge_steps.json` |
| `buyer_type.other.value_share` | Appendix B.1 | 11.1% | `dataset/supplier_contracts.parquet`, `dataset/buyer_types.parquet`, `dataset/buyer_name_fixes.csv` |
| `buyer_type.other_default.share_of_total` | Appendix B.1 | 4.5% | `dataset/supplier_contracts.parquet`, `dataset/buyer_types.parquet`, `dataset/buyer_name_fixes.csv` |
| `calloff.sample.drawn_by_value` | Appendix B.1 | 60 | `validation/samples/calloffs_by_method_rule18_outcomes.csv` |
| `calloff.sample.framework_own_notice` | Appendix B.1 | 6 | `validation/samples/calloffs_by_method_rule18_outcomes.csv` |
| `calloff.sample.largest_read` | Appendix B.1 | 20 | `validation/samples/calloffs_by_method_rule18_outcomes.csv` |
| `calloff.sample.read` | Appendix B.1 | 80 | `validation/samples/calloffs_by_method_rule18_outcomes.csv` |
| `calloff.share` | Appendix B.1 | 7.3% | `validation/samples/calloffs_by_method_rule18_outcomes.csv` |
| `claim_ratings.ac2.linear` | Appendix E.3 | 0.601 | `validation/ratings/answers_*.md` (the five models' answers) |
| `claim_ratings.ac2.quadratic_pa` | Appendix E.3 | 90.0% | `validation/ratings/answers_*.md` (the five models' answers) |
| `claim_ratings.ac2.quadratic_pe` | Appendix E.3 | 59.8% | `validation/ratings/answers_*.md` (the five models' answers) |
| `claim_ratings.ac2.quadratic` | Section 5.3; Appendix E.3 | 0.75 / 0.751 | `validation/ratings/answers_*.md` (the five models' answers) |
| `claim_ratings.expert_medium` | Section 6.1 | three | `expected_outputs/table_E3.csv` |
| `claim_ratings.expert_weak` | Section 6.1 | three | `expected_outputs/table_E3.csv` |
| `claim_ratings.n_claims` | Section 5.3; Section 6.1 | six | `validation/ratings/answers_*.md` (the five models' answers) |
| `claim_ratings.n_models` | Appendix E.3 | five | `validation/ratings/answers_*.md` (the five models' answers) |
| `claim_ratings.tally.above` | Section 5.3 | 18 | `expected_outputs/table_E3.csv` |
| `claim_ratings.tally.below` | Section 5.3 | 1 | `expected_outputs/table_E3.csv` |
| `claim_ratings.tally.equal` | Section 5.3 | 11 | `expected_outputs/table_E3.csv` |
| `correction_effect.groups_move` | Appendix E.3 | 33 | `dataset/supplier_contracts.parquet`, `dataset/footprint_groups.csv`, `validation/ratings/prompt.txt` |
| `correction_effect.stock_move_gbp` | Appendix E.3 | £17.85bn | `dataset/supplier_contracts.parquet`, `dataset/footprint_groups.csv`, `validation/ratings/prompt.txt` |
| `decision_test.res.L.name_only_value_share_all` | Section 5.4 | 80.2% | `dataset/supplier_contracts.parquet` |
| `figure2.other_lines` | Figure 2 | 84 | `expected_outputs/table_B1.csv`, Figure 2's caption |
| `footprint_count.knife.count` | Section 5.2 | Fifteen | `dataset/footprint_groups.csv` |
| `framework_award_check.ceiling_share` | Appendix B.1 | 91.2% | `validation/samples/framework_notices_outcomes.csv` |
| `framework_award_check.ceilings` | Appendix B.1 | 21 | `validation/samples/framework_notices_outcomes.csv` |
| `framework_award_check.read` | Appendix B.1 | 30 | `validation/samples/framework_notices_outcomes.csv` |
| `grouping.rule13_merge_share` | Appendix B.1 | 7.1% | `dataset/supplier_contracts.parquet` |
| `kappa_100.seeds` | Appendix F | 100 | `code/knowledge/concentration.py` |
| `one_group_moved.on_list_minus_1` | Appendix E.1 | 25 | `dataset/footprint_groups.csv` |
| `one_group_moved.on_neither_plus_1` | Section 5.2; Appendix E.1 | 67 | `dataset/footprint_groups.csv` |
| `public_body.lines.gbp` | Appendix B.2 | £93.79bn | `dataset/bridge_steps.json` |
| `public_body.lines.rows` | Appendix B.2 | 3,789 | `dataset/bridge_steps.json` |
| `public_body.lines.share` | Appendix B.2 | 28.7% | `dataset/bridge_steps.json` |
| `rating_sheet.claim2.groups_not_judged` | Appendix E.3 | 20 | `validation/ratings/prompt.txt` |
| `rating_sheet.claim2.groups_on_neither_list` | Appendix E.3 | 19 | `validation/ratings/prompt.txt` |
| `rating_sheet.claim4.assumption_share` | Appendix E.3 | 96.0% | `validation/ratings/prompt.txt` |
| `rating_sheet.claim5.councils_matched` | Appendix E.3 | 8 | `validation/ratings/prompt.txt` |
| `rating_sheet.claim6.upper_bound` | Appendix E.3 | 0 | `validation/ratings/prompt.txt` |
| `rating_sheet.groups` | Appendix E.3 | 59 | `validation/ratings/prompt.txt` |
| `rating_sheet.kappa_N` | Appendix E.3 | 41,383 | `validation/ratings/prompt.txt` |
| `rating_sheet.kappa` | Appendix E.3 | 0.814 | `validation/ratings/prompt.txt` |
| `rating_sheet.rows` | Appendix E.3 | 364,266 | `validation/ratings/prompt.txt` |
| `rating_sheet.value_gbp` | Appendix E.3 | £214.69bn | `validation/ratings/prompt.txt` |
| `rule13.member_groups` | Appendix B.1 | 33 | `validation/ownership/ownership_merges.csv` |
| `rule13.sets` | Appendix B.1 | 14 | `validation/ownership/ownership_merges.csv` |
| `rule15.remaining` | Appendix B.1; Appendix B.2 | £402.8m | `dataset/bridge_steps.json` |
| `rule15.rows` | Appendix B.2 | 106 | `dataset/bridge_steps.json` |
| `rule2.read.notices` | Appendix B.1 | 13 | `validation/two_readers/transparency_and_start_outcomes.csv` |
| `rule2.remaining` | Appendix B.1 | £4.47bn | `dataset/bridge_steps.json` |
| `rule3.read.notices` | Appendix B.1 | 75 | `validation/two_readers/transparency_and_start_outcomes.csv` |
| `rule3.read.out_of_force` | Appendix B.1 | 42 | `validation/two_readers/transparency_and_start_outcomes.csv` |
| `rule4.defence.bridge_contracts` | Section 5.3 | 105 | `dataset/bridge_steps.json` |
| `rule4.defence.product_range_top` | Section 5.3 | £8.56bn | `dataset/bridge_steps.json` |
| `rule_texts.appendix_a.numbers` | Appendix A | 12,830 | `dataset/supplier_contracts.parquet` |
| `rule_texts.rule10.two_readers_award_rows` | Appendix B.1 | One | `dataset/bridge_steps.json` |
| `rule_texts.rule12.copy50_copy_outcomes` | Appendix B.1 | 47 | `validation/two_readers/value_and_copy_checks_outcomes.csv` |
| `rule_texts.rule12.copy50_not_settled` | Appendix B.1 | 2 | `validation/two_readers/value_and_copy_checks_outcomes.csv` |
| `rule_texts.rule12.copy50_one_removed` | Appendix B.1 | 46 | `validation/two_readers/value_and_copy_checks_outcomes.csv` |
| `rule_texts.rule12.copy50_pairs` | Appendix B.1 | 50 | `validation/two_readers/value_and_copy_checks_outcomes.csv` |
| `rule_texts.rule14.changed_contracts` | Appendix B.1 | 1,776 | `dataset/buyer_name_fixes.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule14.changed_names` | Appendix B.1 | 79 | `dataset/buyer_name_fixes.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule14.gigabit_buyer_contracts` | Appendix B.1 | 11 | `dataset/buyer_name_fixes.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule14.kept_contracts` | Appendix B.1 | one | `dataset/buyer_name_fixes.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.awards_value_above_1bn` | Appendix B.1 | 27 | `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.end_p25_differs_from_stated_value_gbp` | Appendix B.1 | £1.08bn | `dataset/stated_ends.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.end_p25_differs_from_stated_with_value` | Appendix B.1 | 19 | `dataset/stated_ends.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.end_p25_differs_from_stated` | Appendix B.1 | 66 | `dataset/stated_ends.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.end_p75_differs_from_stated_value_gbp` | Appendix B.1 | £0.30bn | `dataset/stated_ends.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.end_p75_differs_from_stated_with_value` | Appendix B.1 | 3 | `dataset/stated_ends.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.end_p75_differs_from_stated` | Appendix B.1 | 9 | `dataset/stated_ends.csv`, `dataset/supplier_contracts.parquet` |
| `rule_texts.rule18.stated_end_contracts` | Appendix B.1 | 110 | `dataset/stated_ends.csv` |
| `rule_texts.rule4.ted_pound_figure_rows` | Appendix B.1 | One | `dataset/bridge_steps.json` |
| `rule_texts.rule6.calloffs_unclear` | Appendix B.1 | 13 | `validation/samples/calloffs_by_method_rule18_outcomes.csv` |
| `stock_and_cases.a.first_step.rows` | Appendix B.2 | 369,357 | `dataset/bridge_steps.json` |
| `verdicts.random_check_100m.drawn` | Appendix B.1 | 60 | `validation/samples/blind_sample_sheet_5.csv` |
