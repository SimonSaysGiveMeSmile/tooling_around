# QGIS Walkthrough: Bringing EarthWorks Data into QGIS

## Overview

This walkthrough provides step-by-step instructions for bringing EarthWorks data from Stanford Digital Repository into QGIS. QGIS supports direct HTTPS access to Cloud-Optimized GeoTIFFs (COGs) and FGB files through the Layer Manager.

## Data Sources

All data is accessed via permanent URLs from Stanford Digital Repository. PURLs ensure preservation and citation:

- **PURL**: https://purl.stanford.edu/{id}
- **DOI**: https://doi.org/10.1981/{id}
- **Stacks URL**: https://stacks.stanford.edu/file/{id}/data.zip

## Prerequisites

- QGIS 3.0 or later
- Internet connection for HTTPS access
- QGIS plugins installed (optional but recommended)

## Step-by-Step Walkthrough

### Step 1: Identify the Data

1. Navigate to EarthWorks: https://earthworks.stanford.edu/
2. Search for your dataset
3. Note the PURL ID (e.g., `cr288qn9438` for shapefile polygons)
4. Check if the data is restricted (requires SDR session)

### Step 2: Add Data via Layer Manager

#### Option A: Add Shapefile via HTTPS

1. Open QGIS
2. Go to **Layer** > **Add Layer** > **Add Vector Layer**
3. In the **Data Source Manager**, click **HTTP**
4. Enter the Stacks URL: `https://stacks.stanford.edu/file/{PURL_ID}/data.zip`
5. Click **Add**
6. QGIS will download and extract the shapefile automatically
7. Click **Add** to load the layer into the map canvas

#### Option B: Add COG via HTTPS

1. Open QGIS
2. Go to **Layer** > **Add Layer** > **Add Raster Layer**
3. In the **Data Source Manager**, click **HTTP**
4. Enter the Stacks URL: `https://stacks.stanford.edu/file/{PURL_ID}/data.tif`
5. Click **Add**
6. QGIS will load the COG directly via HTTPS
7. Click **Add** to load the layer into the map canvas

#### Option C: Add FGB via HTTPS

1. Open QGIS
2. Go to **Layer** > **Add Layer** > **Add Vector Layer**
3. In the **Data Source Manager**, click **HTTP**
4. Enter the FGB URL: `https://stacks.stanford.edu/file/{PURL_ID}/data.fgb`
5. Click **Add**
6. QGIS will load the FGB directly via HTTPS
7. Click **Add** to load the layer into the map canvas

### Step 3: Style the Data

1. Right-click the layer in the **Layers** panel
2. Click **Properties**
3. Go to the **Symbology** tab
4. Choose a symbology type (e.g., Single Symbol, Categorized)
5. Click **OK**

### Step 4: Set Coordinate System

1. Right-click the layer in the **Layers** panel
2. Click **Properties**
3. Go to the **Information** tab
4. Verify the CRS (e.g., EPSG:4326 for WGS84)
5. If needed, go to **Set CRS Layer** and choose the appropriate CRS

### Step 5: Citation and Provenance

Always cite the data in your reports and publications:

```
Data Source: Stanford Digital Repository
PURL: https://purl.stanford.edu/{PURL_ID}
DOI: https://doi.org/10.1981/{PURL_ID}
Accessed via: QGIS {version}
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

### FGB Examples

- **Vector tiles**: Available via HTTPS

## Best Practices

1. **Preservation First** - Always reference the PURL for data provenance
2. **Coordinate System** - Verify CRS before analysis
3. **HTTPS Access** - QGIS supports direct HTTPS access to COGs and FGBs
4. **Restricted Data** - Some datasets require authorized SDR session
5. **Performance** - Large COGs may take time to load; consider windowing
6. **Metadata** - Add layer metadata for documentation

## Troubleshooting

### Issue: HTTPS Connection Fails

**Solution**: Check internet connection and firewall settings. Some networks block HTTPS access to certain domains.

### Issue: Restricted Data Access

**Solution**: Contact Stanford Digital Repository for access credentials.

### Issue: Coordinate System Mismatch

**Solution**: Use **Layer** > **Export** > **Save Features As** to reproject the layer.

### Issue: COG Loading Slow

**Solution**: Use QGIS's built-in COG support or install the `gdal` plugin for better COG handling.

## Related Resources

- **EarthWorks**: https://earthworks.stanford.edu/
- **Stanford Digital Repository**: https://purl.stanford.edu/
- **QGIS Documentation**: https://docs.qgis.org/
- **Cloud-Optimized GeoTIFF**: https://github.com/cogeotiff/cogeo
- **QGIS HTTP Plugin**: https://plugins.qgis.org/plugin/qgis-http/

## Next Steps

- Create maps and layouts
- Perform spatial analysis
- Share maps via QGIS Cloud
- Automate workflows with Python scripts

<EOF>