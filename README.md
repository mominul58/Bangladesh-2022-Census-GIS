# Bangladesh 2022 Census GIS

Boundary maps and data tables from the Bangladesh Population and Housing Census 2022, ready for QGIS, ArcGIS, Python and R.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/layers-dark.png">
  <img src="docs/images/layers-light.png" alt="Three maps of Bangladesh showing the 8 divisions, the 64 districts, and the municipalities and city corporations">
</picture>

## Get the files

**GeoPackage.** The (.zip) file includes a GeoPackage (.gpkg) file. Please open with QGIS. Then export the feature as an Esri Shapefile to use in ArcGIS Pro or ArcMap.

**Esri Shapefile.** If you want a direct Esri shapefile to be used in ArcGIS Pro or ArcMap, you can download it from here: [Google Drive folder](https://drive.google.com/drive/folders/1N1Wxl6SxhOl_p98GiT827tLoKuhwReNj?usp=sharing)

<a href="https://drive.google.com/drive/folders/1N1Wxl6SxhOl_p98GiT827tLoKuhwReNj?usp=sharing">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/purpose-note-dark.svg">
    <img src="docs/images/purpose-note-light.svg" width="100%" alt="Write your purpose in the message box with your background">
  </picture>
</a>

## Files in this repository

### Boundaries

Each zip holds one GeoPackage (`.gpkg`) in WGS 84 (EPSG:4326). Every area has its census code, name, population, households, sex ratio and household size.

| Layer | Areas | File |
|---|---|---|
| Division | 8 | [division.zip](division.zip) |
| District | 64 | [district.zip](district.zip) |
| Municipality | 328 | [municipality.zip](municipality.zip) |
| City corporation | 12 | [citycorporation.zip](citycorporation.zip) |

Also in the repository: [upazila.zip](upazila.zip), [union.zip](union.zip), [mauza.zip](mauza.zip), [village.zip](village.zip) and [enumerationarea.zip](enumerationarea.zip).

### Tables

| Table | Covers | File |
|---|---|---|
| Census tables by district | 64 districts, 42 sheets: population, housing, literacy, work, internet use and more | [Excel file (.xlsx)](Tables/bangladesh_bbs_population-and-housing-census-dataset_2022_admin-02.xlsx) |
| Population by age and sex | 544 upazilas and thanas, 5-year age groups | [CSV file (.csv)](Tables/Upazilla_wise_age_group.csv) |

Field meanings and other details are in the [data notes](docs/data-notes.md).

## What you can map

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/district-maps-dark.png">
  <img src="docs/images/district-maps-light.png" alt="Three district maps of Bangladesh showing population density, literacy rate and internet use">
</picture>

These maps are drawn from the files in this repository with [scripts/make_maps.py](scripts/make_maps.py).

## How to use it

**QGIS:** download a zip, extract it, and drag the `.gpkg` file into QGIS.

**ArcGIS Pro or ArcMap:** open the layer in QGIS and export it as an Esri Shapefile, or ask for the shapefiles through the Google Drive link above.

**Python:** run this from the repository folder.

```python
import geopandas as gpd
import pandas as pd

districts = gpd.read_file("zip://district.zip")
table = pd.read_excel("Tables/bangladesh_bbs_population-and-housing-census-dataset_2022_admin-02.xlsx", sheet_name="Merged_All_Table")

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
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/census-levels-dark.png">
  <img src="docs/images/census-levels-light.png" alt="Diagram of census area levels, from division and district down to enumeration area.">
</picture>

## Folders

```
*.zip                 GeoPackage boundary layers
Tables/               Excel and CSV census tables
docs/
  data-notes.md       field meanings and data details
  images/             pictures used on this page
scripts/
  make_maps.py        draws the maps on this page
```

## Source

Census data: Bangladesh Bureau of Statistics (BBS), Population and Housing Census 2022. Please credit BBS when you use it.

Collected and shared by [Md. Mominul Islam](https://www.mominul58.me). To report a problem with the data, [open an issue](https://github.com/mominul58/Bangladesh-2022-Census-GIS/issues).
