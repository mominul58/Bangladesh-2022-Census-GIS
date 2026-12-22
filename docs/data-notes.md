# Data notes

## Boundary fields

All complete layers share these fields. `GEO_CODE` and the other codes are text, so keep the leading zeros.

| Field | Meaning |
|---|---|
| `GEO_CODE` | Full census code of the area |
| `DIVISION_CODE`, `DIVISION_NAME` | Division |
| `DISTRICT_CODE`, `DISTRICT_NAME` | District (not in the division layer) |
| `CITY_CODE`, `CITY_NAME` | City corporation, where it applies |
| `UPAZILA_CODE`, `UPAZILA_NAME` | Upazila (filled in the municipality layer) |
| `MUNICIPALITY_CODE`, `MUNICIPALITY_NAME` | Municipality (filled in the municipality layer) |
| `TOTAL_POP`, `TOTAL_MALE`, `TOTAL_FEMALE` | Population |
| `SEX_RATIO` | Males per 100 females |
| `ENUMERATED_HH`, `QUICK_COUNT_HH` | Households counted in the census and in the quick count |
| `COMPLETION` | Enumerated households as a percentage of the quick count |
| `HH_SIZE` | Average household size |
| `TOTAL_NRB` | Taken to mean non-resident Bangladeshis |
| `LAST_UPDATE_TIME` | When the record was last updated (May 2023) |

`TOTAL_DIVCC`, `TOTAL_DCC`, `TOTAL_UCC`, `TOTAL_ZCC`, `TOTAL_SV`, `TOTAL_EM` and `TOTAL_EA` are empty in every complete layer.

## Incomplete boundary files

These zips are the last part of a split zip. The earlier parts (`.z01`, `.z02` and so on) are missing, so the files cannot be opened or repaired.

| File | Parts in the full set | Share of the data present |
|---|---|---|
| `upazila.zip` | 2 | 30% |
| `union.zip` | 4 | 24% |
| `mauza.zip` | 10 | 1% |
| `village.zip` | 12 | 4% |
| `enumerationarea.zip` | 22 | 4% |

## Mixed-up districts in the Excel file

In `district_census_tables.xlsx`, some values sit next to the wrong district for **Cumilla, Cox's Bazar, Chapainababganj, Joypurhat, Naogaon and Natore**. For example, Cumilla shows the population of Cox's Bazar.

This affects:

- the sheets `Type of Dwelling_HH & Pop`, `Type of Household ` (the one with a space at the end) and `Type of Dwelling, Sex & Dist`
- the 33 columns of `Merged_All_Table` that hold the same data: `Household_Total` to `Population Density`, and every column that starts with `Type of Household_` or `Type of Dwelling, Sex & Dist_`

For population by district, use the sheet ` Population by Sex, Dist & Loca` or the district boundary layer. For households, use `Household by Type of Dwelling` or `Type of Household`.

The other 408 value columns of `Merged_All_Table` match their own sheets for all 64 districts. The original file has not been changed.

## Population totals differ between files

| File | Total population |
|---|---|
| Boundary layers (division and district) | 165,498,422 |
| `district_census_tables.xlsx` | 165,158,616 |
| `upazila_population_by_age_sex.csv` | 165,650,475 |

The first two are close in most districts once the mixed-up rows above are allowed for. The CSV differs much more by district. For Dhaka it gives 18.1 million, against 14.7 million in the other two. Do not mix counts from different files in one calculation.

## File name changes

| Old name | New name |
|---|---|
| `division.zip`, `district.zip`, `municipality.zip`, `citycorporation.zip` | same names, in `data/boundaries/` |
| `upazila.zip`, `union.zip`, `mauza.zip`, `village.zip`, `enumerationarea.zip` | same names, in `data/boundaries/incomplete/` |
| `Upazilla_wise_age_group.csv` | `data/tables/upazila_population_by_age_sex.csv` |
| `bangladesh_bbs_population-and-housing-census-dataset_2022_admin-02.xlsx` | `data/tables/district_census_tables.xlsx` |
