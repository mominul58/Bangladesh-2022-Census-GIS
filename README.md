# Bangladesh 2022 Census GIS

Boundary maps and data tables from the Bangladesh Population and Housing Census 2022, ready for QGIS, ArcGIS, Python and R.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/layers-dark.png">
  <img src="docs/images/layers-light.png" alt="Three maps of Bangladesh showing the 8 divisions, the 64 districts, and the municipalities and city corporations">
</picture>

## Download

### Boundaries

Each zip holds one GeoPackage (`.gpkg`) in WGS 84 (EPSG:4326). Every area has its census code, name, population, households, sex ratio and household size.

| Layer | Areas | File |
|---|---|---|
| Division | 8 | [division.zip](data/boundaries/division.zip) |
| District | 64 | [district.zip](data/boundaries/district.zip) |
| Municipality | 328 | [municipality.zip](data/boundaries/municipality.zip) |
| City corporation | 12 | [citycorporation.zip](data/boundaries/citycorporation.zip) |

> [!WARNING]
> The upazila, union, mauza, village and enumeration area zips are incomplete and will not open. Only the last part of each split zip was uploaded. They are kept in [data/boundaries/incomplete](data/boundaries/incomplete) until the full files are added.

### Tables

| Table | Covers | File |
|---|---|---|
| Census tables by district | 64 districts, 42 sheets: population, housing, literacy, work, internet use and more | [district_census_tables.xlsx](data/tables/district_census_tables.xlsx) |
| Population by age and sex | 544 upazilas and thanas, 5-year age groups | [upazila_population_by_age_sex.csv](data/tables/upazila_population_by_age_sex.csv) |

Please read the [data notes](docs/data-notes.md) before using the tables. Six districts have mixed-up values in some columns of the Excel file, and the three sources do not give the same population totals.

## What you can map

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/district-maps-dark.png">
  <img src="docs/images/district-maps-light.png" alt="Three district maps of Bangladesh showing population density, literacy rate and internet use">
</picture>

These maps are drawn from the files in this repository with [scripts/make_maps.py](scripts/make_maps.py).

## How to use it

**QGIS:** download a zip, extract it, and drag the `.gpkg` file into QGIS.

**ArcGIS Pro or ArcMap:** open the layer in QGIS and export it as an Esri Shapefile. You can also ask for ready-made shapefiles in this [Google Drive folder](https://drive.google.com/drive/folders/1N1Wxl6SxhOl_p98GiT827tLoKuhwReNj?usp=sharing). Please write your purpose and background in the message box.

**Python:** run this from the repository folder.

```python
import geopandas as gpd
import pandas as pd

districts = gpd.read_file("zip://data/boundaries/district.zip")
table = pd.read_excel("data/tables/district_census_tables.xlsx", sheet_name="Merged_All_Table")

joined = districts.merge(table, left_on="DISTRICT_NAME", right_on="District")
joined.plot(column="Literacy Rate_7year+_Overall", legend=True)
```

**R:** extract the zip first.

```r
library(sf)
districts <- st_read("district.gpkg")
plot(districts["TOTAL_POP"])
```

## How the census areas fit together

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/area-levels-dark.png">
  <img src="docs/images/area-levels-light.png" alt="Diagram of census area levels, from division and district down to enumeration area. Blue levels are complete in this repository and grey levels are incomplete.">
</picture>

Blue levels are ready to use. Grey levels are waiting for complete files.

## Folders

```
data/
  boundaries/        GeoPackage layers, one zip each
    incomplete/      zips that need to be uploaded again
  tables/            Excel and CSV census tables
docs/
  data-notes.md      field meanings and known problems
  images/            pictures used on this page
scripts/
  make_maps.py       draws the maps on this page
```

## Source

Census data: Bangladesh Bureau of Statistics (BBS), Population and Housing Census 2022. Please credit BBS when you use it.

Collected and shared by [Md. Mominul Islam](https://www.mominul58.me). To report a problem with the data, [open an issue](https://github.com/mominul58/Bangladesh-2022-Census-GIS/issues).
