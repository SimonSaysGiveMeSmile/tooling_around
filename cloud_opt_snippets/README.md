# Cloud Optimized Snippets

New collection of example Python and R scripts for working with EarthWorks cloud-optimized formats.

## Source Organization

Data and format types are defined in:
- `/Users/maples/Github/tooling_around/metadata/fixtures.yml`
  - Represents all data and format types in EarthWorks
  - Fixtures include: Image single/multi, Index map, Shapefile polygons/points/lines, PMTiles, GeoJSON points/lines/polygons, GeoTIFF variants, IIIF map

Existing code attempts:
- `/Users/maples/Github/tooling_around/snippet_templates`
  - leaflet_vector_open.html
  - leaflet_wms_open.html
  - python_iiif_open.ipynb, python_raster_open.ipynb, python_raster_open_2.ipynb, python_vector_open.ipynb
  - r_raster_open.r, r_vector_open.r

Loose experiments:
- `/Users/maples/Github/tooling_around/script_examples`
  - allmaps-u-chicago.ipynb, fixtures_python_restricted.ipynb, fixtures_python.ipynb, importsInPython.ipynb
  - leaflet_vector_open_testing.html, leafletboilerplate.html, etc.
  - loadInR.r

No files were deleted. This directory contains new, organized examples derived from the above.

## Contents

### Python
- `python_read_geotiff_cog.py` - Cloud-optimized GeoTIFF / COG reading with rasterio
- `python_read_pmtiles.py` - PMTiles vector tiles reading
- `python_read_vector_geojson_wfs.py` - GeoJSON and WFS vector reading with geopandas

### R
- `r_read_geotiff_cog.R` - GeoTIFF/COG reading with terra
- `r_read_pmtiles.R` - PMTiles handling notes
- `r_read_vector_wfs.R` - WFS vector reading with sf

These examples reference PURLs from fixtures.yml, e.g.:
- GeoTIFF EPSG::32735: bb223nv3920
- PMTiles many layers: hf224mw4004
- GeoJSON points: nz577hv6134
- Shapefile polygons: cr288qn9438

Update file names to actual Stacks file names discovered via PURL .xml/.mods metadata.

## Walkthroughs

Step-by-step boilerplates for bringing EarthWorks data into desktop/web GIS:
- `walkthroughs/arcgis_pro.md` - Must download shapefile or COG
- `walkthroughs/arcgis_online.md` - Must download shapefile or COG
- `walkthroughs/qgis.md` - Use HTTPS with FGB or COG via Layer Manager
- `walkthroughs/geolibre.md` - FGB, COG, etc. via HTTPS
