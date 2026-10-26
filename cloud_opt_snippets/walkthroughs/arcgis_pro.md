# Walkthrough: EarthWorks → ArcGIS Pro via GUI download + Python notebook import

**Target:** ArcGIS Pro
**Constraint:** ArcGIS Pro must work with local files. Do not stream FGB/COG via HTTPS.

## Part 1 – Get the data with EarthWorks GUI
1. Open EarthWorks at https://earthworks.stanford.edu
2. Search for the fixture PURL from `metadata/fixtures.yml`, e.g. `cr288qn9438` *Shapefile polygons*.
3. Open the item record. Verify the persistent PURL `https://purl.stanford.edu/cr288qn9438`.
4. Click **Download** → **ZIP archive of all files**. This uses the Stanford Digital Repository and returns a preservation-backed zip.
5. Save to `~/Downloads/cr288qn9438.zip`.
6. Unzip locally to `data/cr288qn9438/`. The shapefile will be e.g. `data/cr288qn9438/your_layer.shp`.

For a COG fixture e.g. `bb223nv3920` *GeoTIFF EPSG::32735*: download the ZIP, extract the `.tif`.

Add the unzipped folder to ArcGIS Pro via Catalog > Add Data > Add Folder Connection.

## Part 2 – First notebook cell: import & ready to use
Copy the entire block below into the first code cell of a new Jupyter notebook. Edit `purl_id` and `shape_name` as needed.

```python
# Install dependencies quietly
!pip install -q geopandas rasterio fiona shapely pyproj

# Imports
import pathlib, zipfile, os
import geopandas as gpd
import rasterio

# --- USER SETTINGS ---
purl_id = "cr288qn9438"  # change to your fixture PURL
# For shapefile, set the base name without extension as it appears in the zip
shape_name = "watersheds"  # e.g. 'watersheds'
# For raster, set tif filename inside zip
raster_name = None  # e.g. "bb223nv3920.tif"

# --- Paths ---
download_dir = pathlib.Path.home() / "Downloads"
zip_path = download_dir / f"{purl_id}.zip"
extract_dir = pathlib.Path.cwd() / "data" / purl_id
extract_dir.mkdir(parents=True, exist_ok=True)

# If you already downloaded via EarthWorks GUI, unzip
if zip_path.exists():
    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(extract_dir)
    print(f"Extracted to {extract_dir}")
else:
    print(f"Zip not found at {zip_path}. Download via EarthWorks GUI first.")

# Load vector
if shape_name:
    shp_path = None
    # find .shp file matching name
    for p in extract_dir.rglob(f"{shape_name}*.shp"):
        shp_path = p
        break
    if shp_path is None:
        raise FileNotFoundError(f"Shapefile {shape_name} not found in {extract_dir}")
    gdf = gpd.read_file(shp_path)
    print(gdf.head())
    print(f"CRS: {gdf.crs}")
    # Ready for analysis
    gdf

# Load raster if needed
if raster_name:
    tif_path = None
    for p in extract_dir.rglob(raster_name):
        tif_path = p
        break
    if tif_path:
        with rasterio.open(tif_path) as src:
            print(src.meta)
            # Example windowed read
            arr = src.read(1)
        arr.shape

print("Data imported and ready. PURL:", f"https://purl.stanford.edu/{purl_id}")
```

## Notes
- Restricted fixtures require an authenticated SDR session for the GUI download.
- Keep the original ZIP for reproducibility and citation.
- Cite the preservation URL `https://purl.stanford.edu/{purl_id}` in methods.

