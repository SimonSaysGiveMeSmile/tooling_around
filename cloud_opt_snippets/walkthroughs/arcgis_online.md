# Walkthrough: EarthWorks → ArcGIS Online via GUI download + Python notebook import

**Target:** ArcGIS Online
**Constraint:** ArcGIS Online requires uploaded files. No direct HTTPS streaming.

## Part 1 – Get the data with EarthWorks GUI
1. Open EarthWorks at https://earthworks.stanford.edu
2. Search for fixture PURL, e.g. `cr288qn9438` *Shapefile polygons* or `bb223nv3920` *GeoTIFF*.
3. Open item record, verify `https://purl.stanford.edu/{purl_id}`.
4. Click **Download** → **ZIP archive of all files**.
5. Save to `~/Downloads/{purl_id}.zip` and unzip to `data/{purl_id}/`.
6. In ArcGIS Online: Content > Add Item > From your computer > upload the zipped shapefile or GeoTIFF.
7. Publish as Hosted Feature Layer / Imagery Layer and note attribution to Stanford Libraries.

## Part 2 – First notebook cell: import & ready to use
Paste this whole cell into a new Jupyter notebook. Edit `purl_id` and `shape_name`/`raster_name`.

```python
# Install dependencies quietly
!pip install -q geopandas rasterio fiona shapely pyproj

import pathlib, zipfile
import geopandas as gpd
import rasterio

# --- USER SETTINGS ---
purl_id = "cr288qn9438"  # change to your fixture PURL
shape_name = "watersheds"  # base name of shapefile in zip, or None
raster_name = None  # e.g. "bb223nv3920.tif" or None

# --- Paths ---
download_dir = pathlib.Path.home() / "Downloads"
zip_path = download_dir / f"{purl_id}.zip"
extract_dir = pathlib.Path.cwd() / "data" / purl_id
extract_dir.mkdir(parents=True, exist_ok=True)

if zip_path.exists():
    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(extract_dir)
    print(f"Extracted to {extract_dir}")
else:
    print(f"Zip not found at {zip_path}. Download via EarthWorks GUI first.")

# Load vector
if shape_name:
    shp_path = next(extract_dir.rglob(f"{shape_name}*.shp"), None)
    if not shp_path:
        raise FileNotFoundError(f"Shapefile {shape_name} not found")
    gdf = gpd.read_file(shp_path)
    print(gdf.head())
    print("CRS:", gdf.crs)
    gdf

# Load raster
if raster_name:
    tif_path = next(extract_dir.rglob(raster_name), None)
    if tif_path:
        with rasterio.open(tif_path) as src:
            print(src.meta)
            arr = src.read(1)
        print("Array shape:", arr.shape)

print("Data imported. Preservation PURL:", f"https://purl.stanford.edu/{purl_id}")
```

## Notes
- File size limits apply in ArcGIS Online.
- Restricted fixtures require authenticated SDR session for GUI download.
- Keep ZIP for reproducibility and cite PURL/DOI.
