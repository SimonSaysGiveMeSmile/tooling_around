# GeoLibre Python Walkthroughs

## Overview

This directory contains step-by-step Python Jupyter notebook walkthroughs for loading and visualizing EarthWorks data via HTTPS using the GeoLibre Python client. All walkthroughs are optimized for use in Python notebooks and demonstrate how to connect to Stanford Digital Repository data without downloading files.

## Purpose

These walkthroughs provide boilerplate code that can be used to create step-by-step tutorials for bringing EarthWorks data into various GIS platforms:

- **ArcGIS Pro** - Must download shapefile or COG
- **ArcGIS Online** - Must download shapefile or COG
- **QGIS** - Use HTTPS with FGB or COG through Layer Manager
- **GeoLibre** - FGB, COG, etc. via HTTPS

## Directory Structure

```
geolibre_python/
├── walkthroughs/
│   ├── arcgis_online.md - ArcGIS Online walkthrough
│   ├── arcgis_pro.md - ArcGIS Pro walkthrough
│   ├── geolibre.md - GeoLibre Python walkthrough
│   ├── qgis.md - QGIS walkthrough
│   ├── README.md - Walkthroughs directory README
│   ├── shapefile-lines/
│   │   └── shapefile-lines.ipynb
│   ├── shapefile-polygons/
│   │   └── shapefile-polygons.ipynb
│   ├── shapefile-points/
│   │   └── shapefile-points.ipynb
│   ├── geojson-lines/
│   │   └── geojson-lines.ipynb
│   ├── geojson-polygons/
│   │   └── geojson-polygons.ipynb
│   ├── geojson-points/
│   │   └── geojson-points.ipynb
│   ├── image-multi-image/
│   │   └── image-multi-image.ipynb
│   ├── image-single-image/
│   │   └── image-single-image.ipynb
│   ├── raster-cog/
│   │   └── raster-cog.ipynb
│   └── vector-pmtiles/
│       └── vector-pmtiles.ipynb
└── README.md
```

## Walkthrough Features

Each notebook includes:

1. **Objective** - Clear statement of what the notebook accomplishes
2. **Background** - Context about GeoLibre and the data source
3. **Requirements** - Python version, Jupyter, internet connection, PURL ID
4. **Data Provenance** - PURL, DOI, and Stacks URL references
5. **Fixtures Reference** - Links to `/Users/maples/Github/tooling_around/metadata/fixtures.yml`
6. **Installation** - Quiet pip install with `-q` flag
7. **Imports** - Inline comments for new programmers
8. **User Settings** - Configurable connection parameters
9. **Connection** - GeoLibre connection establishment
10. **Query** - WFS/WMS request construction
11. **Conversion** - Response to GeoDataFrame (for vector data)
12. **Visualization** - Matplotlib plotting
13. **Notes** - Best practices and next steps

## Installation

Before running any walkthrough, install the base dependencies:

```bash
pip install -q geolibre matplotlib requests
```

Additional dependencies are installed per-notebook as needed:
- `rasterio` - For COG reading
- `pmtiles` - For PMTiles reading
- `pillow` - For image handling

## Usage

1. **Copy a notebook** to your working directory
2. **Modify the PURL ID** in the User Settings section
3. **Run cells sequentially** from top to bottom
4. **Visualize the data** using the provided matplotlib code
5. **Export or analyze** the GeoDataFrame as needed

## Data Sources

All walkthroughs reference data from Stanford Digital Repository via PURLs. See `/Users/maples/Github/tooling_around/metadata/fixtures.yml` for the complete list of available data types and PURLs.

### Vector Data Types

- **Shapefile Points** - `bb434sw7474` (unrestricted), `mx498nz6026` (restricted)
- **Shapefile Polygons** - `cr288qn9438` (unrestricted), `bb099zb1450` (restricted)
- **Shapefile Lines** - `zc952cn1722` (unrestricted), `wn662ny6315` (restricted)
- **GeoJSON Points** - `nz577hv6134`, `qp917dm2243` (slow to load)
- **GeoJSON Lines** - `yt111kw1413`
- **GeoJSON Polygons** - `ch787ty4618`

### Raster Data Types

- **Single Image** - `bc151bq1744`
- **Multi-Image** - `bc151bq1744`
- **Cloud-Optimized GeoTIFF (COG)** - `bb223nv3920`, `bb021mm7809` (restricted), `kq996gp6880`

### Vector Tile Data Types

- **PMTiles** - `hf224mw4004` (many layers)

## Best Practices

1. **Preservation First** - Always reference the PURL for data provenance and citation
2. **CRS Awareness** - Verify coordinate reference system (typically EPSG:4326 for WFS data)
3. **Feature Limiting** - Use `maxFeatures` parameter to load only needed features
4. **Quiet Install** - Use `-q` flag for pip installs to suppress output
5. **Template Ready** - Modify `druid_id` and layer parameters for different data sources
6. **Restricted Data** - Some fixtures require authorized SDR session

## Platform Walkthroughs

For platform-specific instructions on bringing EarthWorks data into GIS software:

- `walkthroughs/arcgis_pro.md` - Must download shapefile or COG
- `walkthroughs/arcgis_online.md` - Must download shapefile or COG
- `walkthroughs/qgis.md` - Use HTTPS with FGB or COG via Layer Manager
- `walkthroughs/geolibre.md` - FGB, COG, etc. via HTTPS

## Related Resources

- **GeoLibre**: https://github.com/geolibre/geolibre
- **GeoServer WFS**: https://docs.geoserver.org/latest/en/user/services/wfs/
- **GeoServer WMS**: https://docs.geoserver.org/latest/en/user/services/wms/
- **Stanford Digital Repository**: https://purl.stanford.edu/
- **EarthWorks**: https://earthworks.stanford.edu/
- **Cloud-Optimized GeoTIFF**: https://github.com/cogeotiff/cogeo
- **PMTiles**: https://github.com/petrikd/pmtiles

## Contributing

To add a new walkthrough:

1. Create a new directory in `walkthroughs/`
2. Name it with type and subtype (e.g., `geo-shapefile-points`)
3. Create a `.ipynb` notebook following the existing template
4. Include objective, background, requirements, and fixtures reference
5. Add quiet install with `-q` flag
6. Include inline comments for new programmers
7. Make code self-sufficient for cut-and-paste use
8. Add notes and best practices section

## License

These walkthroughs are provided as educational materials for Stanford University research computing.

<EOF>