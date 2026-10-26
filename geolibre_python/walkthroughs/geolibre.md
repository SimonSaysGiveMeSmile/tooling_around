# GeoLibre Walkthrough: Direct HTTPS Access to EarthWorks Data

## Overview

This walkthrough provides step-by-step instructions for bringing EarthWorks data from Stanford Digital Repository into Python using the GeoLibre client. GeoLibre enables direct HTTPS access to geospatial data without downloading files.

## Data Sources

All data is accessed via permanent URLs from Stanford Digital Repository. PURLs ensure preservation and citation:

- **PURL**: https://purl.stanford.edu/{id}
- **DOI**: https://doi.org/10.1981/{id}
- **Stacks URL**: https://stacks.stanford.edu/file/{id}/data.zip

## Prerequisites

- Python 3.8 or later
- Jupyter Notebook or Google Colab
- Internet connection
- GeoLibre installed: `pip install -q geolibre`

## Step-by-Step Walkthrough

### Step 1: Identify the Data

1. Navigate to EarthWorks: https://earthworks.stanford.edu/
2. Search for your dataset
3. Note the PURL ID (e.g., `bb434sw7474` for shapefile points)
4. Check if the data is restricted (requires SDR session)

### Step 2: Install Dependencies

```python
# Install GeoLibre and dependencies quietly for beginning users
!pip install -q geolibre matplotlib requests
```

### Step 3: Import Libraries

```python
# Import GeoLibre for GeoServer REST API connection
from geolibre import GeoLibre

# Import matplotlib for visualization
import matplotlib.pyplot as plt

# Import requests for HTTP operations
import requests

# Import geopandas for geospatial data handling
import geopandas as gpd

# Import pandas for data manipulation
import pandas as pd

# Import json for parsing GeoServer responses
import json
```

### Step 4: Configure Connection Parameters

```python
# Define GeoServer connection settings
geoserver_url = "https://geowebservices.stanford.edu/geoserver"

# Define the PURL ID for your data
druid_id = "bb434sw7474"  # Shapefile points fixture

# Define workspace and store names
workspace = "earthworks"
store = "shapefile-points"
layer = "points"

# Construct the full layer name
layer_name = f"{workspace}:{store}:{layer}"

# Print configuration for verification
print(f"GeoServer URL: {geoserver_url}")
print(f"DRUID/PURL ID: {druid_id}")
print(f"Layer name: {layer_name}")
print(f"PURL: https://purl.stanford.edu/{druid_id}")
```

### Step 5: Connect to GeoServer

```python
# Create GeoLibre connection to GeoServer
geolibre = GeoLibre(
    url=geoserver_url,
    workspace=workspace,
    store=store,
    layer=layer
)

# Print connection status
print(f"Connected to GeoServer at {geoserver_url}")
print(f"Workspace: {workspace}")
print(f"Store: {store}")
print(f"Layer: {layer}")
```

### Step 6: Query GeoServer for Feature Collection

```python
# Define WFS query parameters
wfs_url = f"{geoserver_url}/wfs"

# Construct WFS GetFeature request
params = {
    "service": "WFS",
    "version": "1.1.0",
    "request": "GetFeature",
    "typeName": layer_name,
    "outputFormat": "application/json",
    "propertyName": "*",  # Get all properties
    "maxFeatures": "2"  # Load only first two features for quick visualization
}

# Make the WFS request
response = requests.get(wfs_url, params=params)
response.raise_for_status()

# Parse the JSON response
feature_collection = response.json()

# Print feature collection info
print(f"Feature collection type: {feature_collection.get('type')}")
print(f"Number of features: {len(feature_collection.get('features', []))}")
print(f"Properties: {feature_collection.get('properties', [])}")
```

### Step 7: Convert to GeoDataFrame

```python
# Convert WFS response to GeoDataFrame
gdf = gpd.GeoDataFrame(
    feature_collection['features'],
    crs="EPSG:4326"  # Default CRS for WFS data
)

# Print GeoDataFrame info
print(f"GeoDataFrame shape: {gdf.shape}")
print(f"Columns: {list(gdf.columns)}")
print(f"CRS: {gdf.crs}")
print(f"Geometry types: {gdf.geom_type.unique()}")

# Display first two features with attributes
print("\nFirst two features:")
print(gdf.head(2))
```

### Step 8: Visualize the Data

```python
# Create matplotlib figure and axis
fig, ax = plt.subplots(figsize=(10, 8))

# Plot the points using geopandas
gdf.plot(
    ax=ax,
    column=None,  # No color column specified
    categorical=False,
    legend=False,
    linewidth=0,
    edgecolor="black",
    facecolor="blue",
    markersize=50,
    marker="o"
)

# Add title and labels
ax.set_title(f"Shapefile Points - {druid_id}", fontsize=14, pad=10)
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")

# Add grid for better readability
ax.grid(True, alpha=0.3)

# Add data source information
source_text = f"Data source: https://purl.stanford.edu/{druid_id}\nLoaded via GeoLibre WFS (first 2 features)"
ax.text(
    0.02, 0.98, source_text,
    transform=ax.transAxes,
    fontsize=9,
    verticalalignment='top',
    bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5)
)

# Adjust layout to prevent clipping
plt.tight_layout()

# Display the plot
plt.show()
```

### Step 9: Citation and Provenance

Always cite the data in your reports and publications:

```
Data Source: Stanford Digital Repository
PURL: https://purl.stanford.edu/{PURL_ID}
DOI: https://doi.org/10.1981/{PURL_ID}
Accessed via: GeoLibre Python client
```

## Available Data Types

### Vector Data Types

- **Shapefile Points**: `bb434sw7474` (unrestricted), `mx498nz6026` (restricted)
- **Shapefile Polygons**: `cr288qn9438` (unrestricted), `bb099zb1450` (restricted)
- **Shapefile Lines**: `zc952cn1722` (unrestricted), `wn662ny6315` (restricted)
- **GeoJSON Points**: `nz577hv6134`, `qp917dm2243` (slow to load)
- **GeoJSON Lines**: `yt111kw1413`
- **GeoJSON Polygons**: `ch787ty4618`

### Raster Data Types

- **Single Image**: `bc151bq1744`
- **Multi-Image**: `bc151bq1744`
- **Cloud-Optimized GeoTIFF (COG)**: `bb223nv3920`, `bb021mm7809` (restricted), `kq996gp6880`

### Vector Tile Data Types

- **PMTiles**: `hf224mw4004` (many layers)

## Best Practices

1. **Preservation First** - Always reference the PURL for data provenance
2. **CRS Awareness** - Verify coordinate reference system (typically EPSG:4326 for WFS data)
3. **Feature Limiting** - Use `maxFeatures` parameter to load only needed features
4. **Quiet Install** - Use `-q` flag for pip installs to suppress output
5. **Template Ready** - Modify `druid_id` and layer parameters for different data sources
6. **Restricted Data** - Some fixtures require authorized SDR session

## Troubleshooting

### Issue: Connection Fails

**Solution**: Check internet connection and firewall settings. Some networks block access to GeoServer.

### Issue: Restricted Data Access

**Solution**: Contact Stanford Digital Repository for access credentials.

### Issue: CRS Mismatch

**Solution**: Verify CRS in WFS response and adjust `crs` parameter in GeoDataFrame constructor.

### Issue: Large Dataset Loading Slow

**Solution**: Use `maxFeatures` parameter to load only needed features.

## Related Resources

- **EarthWorks**: https://earthworks.stanford.edu/
- **Stanford Digital Repository**: https://purl.stanford.edu/
- **GeoLibre**: https://github.com/geolibre/geolibre
- **GeoServer WFS**: https://docs.geoserver.org/latest/en/user/services/wfs/
- **GeoServer WMS**: https://docs.geoserver.org/latest/en/user/services/wms/
- **Cloud-Optimized GeoTIFF**: https://github.com/cogeotiff/cogeo
- **PMTiles**: https://github.com/petrikd/pmtiles

## Next Steps

- Load more features by removing `maxFeatures` parameter
- Style data by attribute using `column` parameter
- Export GeoDataFrame for further analysis
- Try with other data types (polygons, lines, COGs, PMTiles)

<EOF>