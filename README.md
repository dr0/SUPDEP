# SUPDEP: data and code for 'What the Record Knew: Strength of Knowledge About Supplier Dependence in Open UK Procurement Data'

SUPDEP 1.0.0 holds the derived data of a study of supplier dependence in UK public procurement. The data cover the supplier contracts in force on 31 July 2025. They come from the notices of five portals: Contracts Finder, Find a Tender, Public Contracts Scotland, Sell2Wales and Tenders Electronic Daily. The record, as fetched by 12 November 2026, holds 341,255 supplier contracts in force on 31 July 2025, with £232.54bn of remaining value. The release goes with the paper of the same title. The paper's appendices are in its Supporting Information.

The repository also holds the code that recomputes part of the paper's figures from these files, the values the paper prints and the material of its blind checks. It includes a rulebook with the text of each rule, and a script that downloads the raw inputs again from the portals and the Open Contracting Partnership's Data Registry. Raw notices are not redistributed, and fields that may hold personal data are withheld or coded (`MASKING_POLICY.md`).

## Offline reproduction

From the repository's root, with Python 3.13, make the environment of `requirements.txt` (see Environment) and run the two commands with its Python:

```
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python code/reproduce.py                  # -> "153/153 checks passed"
.venv/bin/python code/checks/verify_manifest.py     # -> every listed file matches MANIFEST.sha256
```

On Windows, write `.venv\Scripts\python.exe` for `.venv/bin/python`, for example `.venv\Scripts\python.exe code\reproduce.py`.

`expected_outputs/printed_numbers.csv` lists 2,122 numbers the paper prints. For each number, it gives where the number prints and the key bound to it at that place, if any. For a table cell, it also gives the table check of `code/reproduce.py` that compares it, if any. Of these, 662 are figures of the text that are bound to a key, one for each figure and place. The other 1,460 are table cells that hold a digit, each at its place in its table. Of these cells, 118 carry the key of the figure printed in them. Label cells, years, dates and cells built from data or from several figures carry none. A number up to twenty can print as a word. Numbers in the text with no key are not in the file. Among them are years, dates, section, table, rule and claim numbers, definitions, method constants, cited figures, and counts, sums and differences of figures given beside them. A figure printed again in the section where it is bound is not in the file either. Of the file's 2,122 printed numbers, `code/reproduce.py` checks 734. It recomputes 406 of them from the data files. The other 328 are taken from the recorded bridge (`dataset/bridge_steps.json`).

`code/reproduce.py` makes 153 checks. 145 of them check single figures. 95 of these are figures of `expected_outputs/printed_figures.csv`. That file lists 650 registered figures, one per key, each with the places where a number the paper prints is bound to its key. The other 50 are figures of `expected_outputs/checked_figures.csv`, which holds 50 figures that the paper does not print at a place bound to their key. The last 8 checks compare tables and lists; 4 of them (Tables A.1, E.1, E.3 and E.4) compare only a part of the table. For each check, the table below gives what it compares and what it leaves out:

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

Of the 145 single figures, 65 are recomputed from the data files. The other 80 are lines of the bridge of Table B.1, including the 2 figures of its first line, the rules applied mechanically. These figures and Table B.1 itself come from the recorded bridge (`dataset/bridge_steps.json`, with its labels and call-off split in `dataset/bridge_line_labels.json` and `dataset/bridge_calloff_split.json`). The script checks that the lines add up to the best estimate and that the printed forms match. A bridge line that the file does not hold fails its check.

`code/reproduce.py` compares each result with the registered value in `expected_outputs/`, or the monthly counts with `dataset/monthly_counts.csv`, and prints one line per check. It exits 0 when every check passes and 1 if any fails. It needs no network and no account, writes no file and takes about 40 seconds. The checks cover these figures:

- the headline, which is the supplier contracts in force and their remaining value, and the mechanical figure, which comes before the rule steps, checks and judged corrections of Table B.1;
- the contracts with and without remaining value, by reason;
- Tables A.1 to A.3 and the monthly counts of Appendix A, with the share of value in the second part of the collection and the leading-digit test;
- Table B.1, every line of the bridge from the mechanical figure to the best estimate, and each bridge line's printed count and change;
- the concentration figures of Section 5.1 and Appendix C, over the 39,769 supplier groups and over the supplier contracts, with κ and its threshold lines;
- Table E.1, the 92 supplier groups with a cross-body footprint under all 30 alternatives, and the group counts of Table E.2 at each threshold;
- the five models' ratings in Table E.3 and their spread in Table E.4.

The mean of κ over the 100 resampling runs and its range (Section 5.1, Figure 3) are not reproduced digit for digit. The group codes are in a random order, so the samples drawn here differ from those of the paper.

The paper's figures are not rebuilt here. Figure 1 is a diagram. The data of Figure 2 are in `dataset/bridge_steps.json`, and those of Figure 3 are the κ figures of `expected_outputs/printed_figures.csv`. The data of Figure 4 are in `dataset/footprint_groups.csv`, and those of Figure 5 in `expected_outputs/table_E3.csv`.

A further 29 figures of `expected_outputs/printed_figures.csv` are checked through a table or under another key. For each, its key is bound to a table cell in `expected_outputs/printed_numbers.csv` that a table check compares, or `code/reproduce.py` checks the same computation under another key. The other 526 figures of `expected_outputs/printed_figures.csv` are not recomputed here. `docs/coverage.md` lists each of them with its reason. Of these, 448 come from inputs that this repository does not hold. Such inputs are frames of the pipeline, earlier stocks, simulations, withheld verdicts, the separate implementation's records, Companies House profiles and notice texts. Some of these figures can also be counted from files of this repository. The inputs of the other 78 are files of this repository, but no script checks them by their own key. The files of each are listed in the section "Figures whose inputs are in this repository" of `docs/coverage.md`. So 95, 29 and 526 make all 650 figures of the file.

The second command, `code/checks/verify_manifest.py`, checks every file against `MANIFEST.sha256`, except `MANIFEST.sha256` itself, the `.git` folder and the environment folder `.venv/`.

## The dataset

`dataset/supplier_contracts.parquet` holds the stock, with one record per supplier contract in force on 31 July 2025 (341,255 records). Each record gives the contract's portal, notice, lot, supplier group, buyer and a coarse buyer type (the five types of rule 14 are in `buyer_types.parquet`). The buyer name is empty on 29 records. Each record also gives the value in pounds, the start and end dates with the source of the end, the framework tag and the flags of the rules. The value in pounds is empty on 205,718 records, none of them with remaining value. The remaining value on the stock date is `live_value`. The counts and remaining values of the stock that `code/reproduce.py` recomputes, among them the headline, Tables A.1 to A.3 and the monthly counts, are sums or counts over this file. Its buyer fields hold the buyer as published, before the fixes of rule 14 in `buyer_name_fixes.csv` and the buyer types of `buyer_types.parquet`. Its agent flag differs from the paper's flag for a buyer that is a portal or agent buying for others. The paper's flag also matches the published buyer name against `buyer_agent_names.csv`. Its end source is set before rules 9, 10, 12 and 18 apply the stated ends of earlier notices, modifications, removed copies and two-reader verdicts. Those rules change the end of 1,622 contracts, which `dataset/stated_ends.csv` marks.

The award month of a contract is the month of `known_date`, the date by which the award is dated (Appendix A of the paper). On Tenders Electronic Daily it is the award date plus the median delay to publication. On Contracts Finder it is the procedure's earliest publication in the first part of the collection, and the award notice's own publication in the second. It can fall before or after the publication date of Section 4.3. It can also be later than 31 July 2025, so Tables A.1 and A.2 show award months after the stock date.

The supplier group `group_id` is the grouping used for the paper's group figures. Groups outside Table E.1 carry neutral codes in a random order, and the same code in every file; records whose cleaned supplier name is empty carry `unattributed`.

The other files of `dataset/` hold the monthly counts, the buyer types and name fixes, and the inputs of the tables that are not sums over the stock alone.

| file | content |
| --- | --- |
| `monthly_counts.csv` | per portal and award month, the supplier contracts in force and their remaining value (Appendix A) |
| `stated_ends.csv` | the 1,622 supplier contracts whose end a rule stated after the end source was set (rules 9, 10, 12 and 18) |
| `buyer_agent_names.csv` | the name list of rule 14: the portals, buying agents and shared services that buy for others |
| `buyer_types.parquet`, `buyer_name_fixes.csv` | the buyer type of each notice and buyer of the stock (rule 14 in `docs/rulebook.md`), set after the buyer-name fixes |
| `footprint_by_alternative.parquet` | per supplier group and per alternative (30), the public bodies served, buyer types and value per year |
| `footprint_groups.csv` | the groups of Table E.1 with their list status, from the readers and checks of Section 4.4 and Table B.2 of the paper |
| `bridge_steps.json`, `bridge_line_labels.json`, `bridge_calloff_split.json` | the bridge from the mechanical figure to the best estimate (Table B.1), with each rule step's contracts and change, and the paper's labels |

Every field of every data file is described in `DATA_DICTIONARY.md`, with the file's sha256. Open the CSV files with every field as text. Some company numbers begin with zeros, months are written YYYY-MM, and some display cells begin with a plus sign.

Except the model ratings that `code/knowledge/ratings.py` uses, the files under `validation/` are the checks' tables, documented in `DATA_DICTIONARY.md`; no runnable script uses them except to check their hashes.

The blind readers were separate instances of a language model (Claude Opus 5.5), each given the case and the written rule (Section 4.7). For most checks our verdict was in a file they could open (Appendix B.3).

## Map from the paper to this repository

| Paper section | What it describes | Where it is here |
| --- | --- | --- |
| 4.1 | data and sources | `code/fetch/` (retrieval manifest and download); `dataset/supplier_contracts.parquet` (`source`, `batch`) |
| 4.2 | exposure on a date | `code/exposure/` |
| 4.3 | publication dates and the hidden share | the hidden shares: `docs/coverage.md`; the publication dates are not in this repository (`known_date` is the date by which the award is dated, Appendix A) |
| 4.4 | shared exposure and strategic supplier lists | `code/knowledge/footprint.py`; `dataset/footprint_groups.csv`; `validation/ownership/` |
| 4.5 | strength of knowledge | `code/knowledge/ratings.py`; `validation/ratings/` (the prompt and the five model answers) |
| 4.6, 5.4 | decision test | `docs/coverage.md` |
| 4.7 | alternatives and checks | `dataset/footprint_by_alternative.parquet`; `validation/` |
| 5.1 | stock and concentration | `code/exposure/stock.py`; `code/rules/bridge.py`; `code/knowledge/concentration.py` |
| 5.2 | shared exposure | `code/knowledge/footprint.py` |
| 5.3 | strength of knowledge | `code/knowledge/ratings.py`; `docs/coverage.md` |
| 5.5 | supplier failures | `docs/coverage.md` |
| Appendix A | sources and coverage | `code/exposure/stock.py` (Tables A.1 to A.3); `dataset/monthly_counts.csv`; `code/fetch/retrieval_manifest.csv` |
| Appendix B | rules, bridge, checks and alternatives | `docs/rulebook.md`; `code/rules/bridge.py` (Table B.1); `validation/` (Table B.2; `validation/samples/` holds the sheets of rule 18's one-reader check and the samples of rule 6's and rule 18's checks) |
| Appendix C | concentration measure | `code/knowledge/concentration.py`; `docs/coverage.md` |
| Appendix D | supplier failures | `docs/coverage.md` |
| Appendix E | groups, ratings and checks | `code/knowledge/footprint.py` (Tables E.1 and E.2); `validation/ratings/` (Tables E.3 and E.4); the samples of Appendices E.4 and E.5 are not in this repository |
| Appendix F | separate implementation and comparison | `docs/coverage.md` |

## Repository layout

```
README.md            this file
DATA_DICTIONARY.md   every field of every data file, with its sha256
MASKING_POLICY.md    what is masked or withheld, and why
LICENSE              code MIT, data CC BY 4.0, with the source credits
CITATION.cff         how to cite the release
MANIFEST.sha256      sha256 of every other file of the release
requirements.txt     the Python packages
dataset/             the stock of supplier contracts, the monthly counts and the inputs of the tables
expected_outputs/    the values the paper prints, and its Tables A.1 to A.3, B.1, E.1, E.3 and E.4
validation/          blind checks (sample sheets, two-reader verdicts, ownership chains, list checks) and the model ratings
docs/                coverage.md and the rulebook
code/                reproduce.py and one folder per method step: exposure/, rules/, knowledge/, checks/, fetch/
.zenodo.json         the archive record's metadata
.gitignore           files git leaves out
.gitattributes       line endings
```

The scripts in `code/` run from the shipped files.

## Environment

Python 3.13, with the packages pinned in `requirements.txt`. Python 3.13 receives security fixes until October 2029. The reproduction uses numpy, pandas and pyarrow, and the download uses requests. Where Python does not complete a certificate chain, the download falls back to curl. The reproduction was tested on Windows 10 and takes about 40 seconds. It was not tested on Linux or macOS. A full `fetch` makes 11,960 requests with a pause of one second between them. So it takes more than 3 hours and downloads 7.56 GB.

```
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt        (Windows: .venv\Scripts\python.exe)
```

## Masking and withholding

Raw notices, their titles, descriptions and contact fields, supplier names, and the Companies House records of individuals are withheld; `validation/ownership/ownership_chains.csv` holds company-level ownership chains taken from Companies House. A buyer name that may name a person is withheld, and supplier group ids outside Table E.1 are neutral codes, apart from `unattributed`. A withheld field is left out or replaced by a code. No record of the stock is dropped (`code/reproduce.py` checks the number of records under the key `headline_stock.in_force.best.rows`), so the counts and values still reconcile. Details are in `MASKING_POLICY.md`.

## Running and rebuilding from source

In these tables, `python` is the environment's Python (`.venv/bin/python`, or `.venv\Scripts\python.exe` on Windows).

| offline command | result |
| --- | --- |
| `python code/reproduce.py` | the 153 checks above |
| `python code/checks/verify_manifest.py` | every file against `MANIFEST.sha256`, except the manifest itself, `.git` and `.venv/` |
| `python code/checks/counts.py` | the counts of records, groups, alternatives, checks and printed numbers given in this README |
| `code/checks/compare.py` | compares a recomputed figure with the registered value the paper prints, and loads the expected tables (imported by `code/reproduce.py`) |
| `python code/fetch/fetch_inputs.py plan` | the raw inputs by source: 11,962 files, 7.56 GB |
| `python code/fetch/fetch_inputs.py verify --dir DIR` | files you hold, checked against the retrieval manifest |

| network command | result |
| --- | --- |
| `python code/fetch/fetch_inputs.py fetch --out DIR` | downloads the raw inputs from the addresses in the manifest and checks each against it |

The rebuild starts from the raw inputs. The `fetch` command downloads the files of the retrieval manifest from their addresses in it, except two form submissions to Sell2Wales. It compares the sha256 of each file with ours. For 12 files the manifest's address lacks the query that was sent (7 Contracts Finder `search_notices/json` answers and 5 Sell2Wales search pages). A download from that address does not repeat the request. The manifest also lists the connection tests made with the downloads, with `kind` set to `connection test`. Some services stamp each answer with the time of the request, and the manifest's files fall in three classes. For 3,447 files it gives the sha256 of the content without the stamp. For 85 more files the answer carries no stamp, so the hash of the bytes is the hash of the content. They are bulk files, files of kind `registry_file`, Sell2Wales notice pages and nine connection tests. The two classes together make the 3,532 files that a repeated download can be compared with. The `fetch` command can download 3,530 of them; the other 2 are the form submissions it skips. For 8,430 files, the answers of Find a Tender's API and the Tenders Electronic Daily notice pages, the release holds only the hash of the bytes received. The check can compare these only where the service returns the same bytes. The sources are live services that revise and withdraw notices, so a later download can differ from ours. The report lists every file that differs. Download one file at a time and keep the pause between requests. Stop when a service answers 429 or 503. `fetch` works within these limits, with a pause of one second unless `--sleep` changes it. A full run also requests the six robots files that the manifest lists as connection tests. Companies House records are not in the retrieval manifest, and no runnable script downloads them. For a rebuild, fetch them from the Companies House API with your own key. They hold personal data and are not redistributed as downloaded; `validation/ownership/ownership_chains.csv` holds company-level fields taken from them.

From the raw inputs, the study's pipeline builds the award records. It applies the rules of Appendix B in its own order, which differs from the order of the appendix. It writes the stock and the bridge that `dataset/` holds. The code that writes the footprint table is not in this release; `code/knowledge/footprint.py` loads the table from `dataset/`. The pipeline ran in the study's own environment, on intermediate files that are not part of this repository, and its code is not part of this release.

| source | terms |
| --- | --- |
| Contracts Finder, Find a Tender, Public Contracts Scotland, Sell2Wales | Open Government Licence v3.0 |
| Tenders Electronic Daily | the European Commission's reuse policy (Decision 2011/833/EU) |
| Companies House | Open Government Licence v3.0 |
| European Central Bank exchange rates | reuse with the source acknowledged |
| The Department of Health and Social Care's published list of strategic suppliers in health | Open Government Licence v3.0 |
| The Cabinet Office's published list of strategic suppliers | Open Government Licence v3.0 |
| The Gazette (insolvency notices) | Open Government Licence v3.0; personal data in the notices is excluded from reuse and is not included |
| The Open Contracting Partnership's Data Registry (the bulk files of Contracts Finder, Find a Tender and Sell2Wales) | the publishers' terms above, through the Registry |
| eTendersNI (its robots file and search form only; no notice was downloaded) | the site's own terms of use |

These inputs are not in the retrieval manifest:

| input | source and address | terms |
| --- | --- | --- |
| company profiles and ownership records | Companies House API, https://developer.company-information.service.gov.uk/ (a key is needed) | Open Government Licence v3.0 |
| exchange rates | European Central Bank euro reference rates, https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/ | reuse with the source acknowledged |
| the Gazette file of insolvency notices | The Gazette, https://www.thegazette.co.uk/insolvency | Open Government Licence v3.0; personal data in the notices is excluded from reuse and is not included |
| the strategic supplier lists | Cabinet Office, https://www.gov.uk/government/publications/strategic-suppliers; Department of Health and Social Care, https://www.gov.uk/government/news/dhsc-appoints-business-leaders-to-manage-strategic-suppliers | Open Government Licence v3.0 |

## Licence and citation

Code is released under the MIT licence and data under CC BY 4.0, with the source credits in `LICENSE`. Cite the release with `CITATION.cff`. A dataset DOI will be added on publication.
