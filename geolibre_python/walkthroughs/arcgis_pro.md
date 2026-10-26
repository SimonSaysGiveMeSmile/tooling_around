# ArcGIS Pro Walkthrough: Bringing EarthWorks Data into ArcGIS Pro

## Overview

This walkthrough provides step-by-step instructions for bringing EarthWorks data from Stanford Digital Repository into ArcGIS Pro. ArcGIS Pro requires downloading shapefiles or Cloud-Optimized GeoTIFFs (COGs) before use.

## Data Sources

All data is accessed via permanent URLs from Stanford Digital Repository. PURLs ensure preservation and citation:

- **PURL**: https://purl.stanford.edu/{id}
- **DOI**: https://doi.org/10.1981/{id}
- **Stacks URL**: https://stacks.stanford.edu/file/{id}/data.zip

## Prerequisites

- ArcGIS Pro 2.8 or later
- Internet connection for initial download
- Stanford Digital Repository access credentials (for restricted data)

## Step-by-Step Walkthrough

### Step 1: Identify the Data

1. Navigate to EarthWorks: https://earthworks.stanford.edu/
2. Search for your dataset
3. Note the PURL ID (e.g., `cr288qn9438` for shapefile polygons)
4. Check if the data is restricted (requires SDR session)

### Step 2: Download the Data

#### Option A: Download Shapefile

1. Go to the Stacks object page: https://stacks.stanford.edu/object/{PURL_ID}
2. Click on the data file link (e.g., `data.zip`)
3. Download the ZIP file to your local machine
4. Extract the ZIP file to a folder in ArcGIS Pro

#### Option B: Download Cloud-Optimized GeoTIFF (COG)

1. Go to the Stacks object page: https://stacks.stanford.edu/object/{PURL_ID}
2. Click on the COG file link (e.g., `data.tif`)
3. Download the COG file to your local machine
4. Add the COG to your ArcGIS Pro project

### Step 3: Add Data to ArcGIS Pro

#### For Shapefiles

1. Open ArcGIS Pro
2. Go to **Insert** tab > **Data** > **Add Data**
3. Browse to the extracted shapefile folder
4. Select the `.shp` file
5. Click **Add**

#### For COGs

1. Open ArcGIS Pro
2. Go to **Insert** tab > **Data** > **Add Data**
3. Browse to the COG file
4. Select the `.tif` file
5. Click **Add**

### Step 4: Verify the Data

1. Open the **Contents** pane
2. Verify the layer is displayed correctly
3. Check the coordinate system (right-click layer > **Properties** > **Source**)
4. Review attribute table (right-click layer > **Open Attribute Table**)

### Step 5: Citation and Provenance

Always cite the data in your reports and publications:

```
Data Source: Stanford Digital Repository
PURL: https://purl.stanford.edu/{PURL_ID}
DOI: https://doi.org/10.1981/{PURL_ID}
Accessed via: ArcGIS Pro {version}
```

## Available Data Types

### Shapefile Examples

- **Shapefile Points**: `bb434sw7474` (unrestricted), `mx498nz6026` (restricted)
- **Shapefile Polygons**: `cr288qn9438` (unrestricted), `bb099zb1450` (restricted)
- **Shapefile Lines**: `zc952cn1722` (unrestricted), `wn662ny6315` (restricted)

### COG Examples

- **GeoTIFF EPSG::32735**: `bb223nv3920`
- **GeoTIFF EPSG::4326 (restricted)**: `bb021mm7809`
- **GeoTIFF EPSG::4326 (nodata configured)**: `kq996gp6880`

## Best Practices

1. **Preservation First** - Always reference the PURL for data provenance
2. **Coordinate System** - Verify CRS before analysis
3. **Data Volume** - Large datasets may take time to download
4. **Restricted Data** - Some datasets require authorized SDR session
5. **Backup** - Save your project with downloaded data

## Troubleshooting

### Issue: Download Fails

**Solution**: Check internet connection and try again. Some files may be temporarily unavailable.

### Issue: Restricted Data Access

**Solution**: Contact Stanford Digital Repository for access credentials.

### Issue: Coordinate System Mismatch

**Solution**: Use **Data** > **Manage Projections** to reproject layers.

## Related Resources

- **EarthWorks**: https://earthworks.stanford.edu/
- **Stanford Digital Repository**: https://purl.stanford.edu/
- **ArcGIS Pro Documentation**: https://pro.arcgis.com/en/pro-app/
- **Cloud-Optimized GeoTIFF**: https://github.com/cogeotiff/cogeo

## Next Steps

- Explore ArcGIS Pro geoprocessing tools
- Create maps and layouts
- Share maps via ArcGIS Online
- Perform spatial analysis

<EOF>