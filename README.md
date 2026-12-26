The US marriage rate fell from 8.2 per 1,000 people in 2000 to 6.3 in 2024; the divorce rate fell faster, from 4.0 to 2.3. Marriages and divorces in the US per 1,000 people, every year since 2000, and by state since 1990. From the CDC's National Center for Health Statistics (NCHS).

This is a frozen snapshot of the 2000-2024 tables, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Fewer marriages, far fewer divorces.** The marriage rate fell by almost a quarter from 2000 to 2024 (8.2 to 6.3 per 1,000 people), with a dip to 5.1 in 2020. The divorce rate fell by more than 40%, from 4.0 to 2.3.
- **2.1 million weddings** took place in 2024, fewer than the 2.3 million of 2000, in a population a fifth larger.
- **Nevada is still the wedding capital**: 24.8 marriages per 1,000 residents in 2024, four times the national rate, largely because couples travel there to marry. In 1990 it was 99. Utah (13.4) and Hawaii (12.4) come next; Utah's sharp 2024 rise may reflect online weddings for couples who live elsewhere.

## Data

### data/us-marriage-divorce-national.csv

One row per year, 2000-2024: `marriages`, the population used, and `marriage_rate` per 1,000 people; `divorces` (including annulments), the population of the reporting states, and `divorce_rate`; and a note column for each listing states missing that year.

### data/us-marriage-divorce-states.csv

One row per state (50 states and DC) and year, for 1990, 1995 and every year from 2000 to 2024: `marriage_rate` and `divorce_rate` per 1,000 residents. A cell is empty where NCHS has no figure.

Values are copied from the NCHS tables; footnote markers in the year cells are moved into the note columns.

## Caveats

- **Divorce figures leave out several states.** California, Hawaii, Indiana and Minnesota (and New Mexico since 2016) do not report divorces to NCHS, so the national divorce rate covers about 285 million of 340 million people, and those states have no divorce rate in recent years (Indiana in any year). The group has changed: the 2000 rate leaves out California, Indiana, Louisiana and Oklahoma. Louisiana's divorce rate (under 1 per 1,000 since 2022) looks under-reported.
- **Weddings are counted where they happen**, not where the couple lives, which inflates rates in wedding destinations such as Nevada, Hawaii and Utah.
- **No state marriage rates for 2023.** In the NCHS table every state's 2023 marriage rate repeats its 2022 rate, an error in the source, so those cells are left empty. The national figures for 2023 are not affected.
- **Provisional counts.** NCHS publishes these as provisional figures; marriage and divorce counts before 2013 are rounded to the nearest thousand.

## Source and licence

Source: CDC/NCHS National Vital Statistics System, marriage and divorce data tables (FastStats, https://www.cdc.gov/nchs/fastats/marriage-divorce.htm): national-marriage-divorce-rates-00-24.xlsx, state-marriage-rates-90-95-00-24.xlsx and state-divorce-rates-90-95-00-24.xlsx from https://www.cdc.gov/nchs/data/dvs/marriage-divorce/, retrieved 19 December 2026. `archive/` holds the three files as downloaded and `SHA256SUMS`.

Licence: public domain. The data are a work of the US federal government and are not subject to copyright in the United States. Please credit CDC/NCHS, National Vital Statistics System.

## Upkeep

Frozen snapshot of the 2000-2024 tables. NCHS puts the last year in the file names, so the 2025 edition will have new URLs; to update, change them in `scripts/fetch.sh`, run it and `python3 scripts/build.py` (needs `openpyxl`), and update the figures quoted here.
