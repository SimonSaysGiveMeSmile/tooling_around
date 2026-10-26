# ArcGIS Online Walkthrough: Bringing EarthWorks Data into ArcGIS Online

## Overview

This walkthrough provides step-by-step instructions for bringing EarthWorks data from Stanford Digital Repository into ArcGIS Online. ArcGIS Online requires downloading shapefiles or Cloud-Optimized GeoTIFFs (COGs) before use.

## Data Sources

All data is accessed via permanent URLs from Stanford Digital Repository. PURLs ensure preservation and citation:

- **PURL**: https://purl.stanford.edu/{id}
- **DOI**: https://doi.org/10.1981/{id}
- **Stacks URL**: https://stacks.stanford.edu/file/{id}/data.zip

## Prerequisites

- ArcGIS Online account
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
4. Extract the ZIP file

#### Option B: Download Cloud-Optimized GeoTIFF (COG)

1. Go to the Stacks object page: https://stacks.stanford.edu/object/{PURL_ID}
2. Click on the COG file link (e.g., `data.tif`)
3. Download the COG file to your local machine

### Step 3: Add Data to ArcGIS Online

#### Method A: Add to My Content

1. Sign in to ArcGIS Online: https://www.arcgis.com/home
2. Click **My Content** in the top navigation
3. Click **Upload**
4. Drag and drop the shapefile or COG file
5. Click **Upload**
6. Add a title and description
7. Click **Save**

#### Method B: Add to Map

1. Sign in to ArcGIS Online
2. Click **Maps** in the top navigation
3. Click **Create Map**
4. Click **Add Layer**
5. Click **Add Data**
6. Browse to the downloaded file
7. Select the file and click **Add**

### Step 4: Style the Data

1. Right-click the layer in the **Contents** pane
2. Click **Properties**
3. Go to the **Symbology** tab
4. Choose a symbology type (e.g., Unique Values, Graduated Colors)
5. Click **OK**

### Step 5: Share the Map

1. Click the **Share** button in the map
2. Choose who can access the map (e.g., Public, Organization)
3. Click **Save**

### Step 6: Citation and Provenance

Always cite the data in your reports and publications:

```
Data Source: Stanford Digital Repository
PURL: https://purl.stanford.edu/{PURL_ID}
DOI: https://doi.org/10.1981/{PURL_ID}
Accessed via: ArcGIS Online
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
5. **Metadata** - Add descriptive metadata to your uploaded layers
6. **Versioning** - Keep track of data versions for reproducibility

## Troubleshooting

### Issue: Upload Fails

**Solution**: Check file size limits (ArcGIS Online has upload limits). Try compressing large files.

### Issue: Restricted Data Access

**Solution**: Contact Stanford Digital Repository for access credentials.

### Issue: Symbology Issues

**Solution**: Ensure attribute values are appropriate for the chosen symbology type.

## Related Resources

- **EarthWorks**: https://earthworks.stanford.edu/
- **Stanford Digital Repository**: https://purl.stanford.edu/
- **ArcGIS Online Documentation**: https://doc.arcgis.com/en/arcgis-online/
- **Cloud-Optimized GeoTIFF**: https://github.com/cogeotiff/cogeo

## Next Steps

- Create web maps and stories
- Share maps with collaborators
- Build apps using ArcGIS Online
- Integrate with ArcGIS Experience Builder

<EOF>