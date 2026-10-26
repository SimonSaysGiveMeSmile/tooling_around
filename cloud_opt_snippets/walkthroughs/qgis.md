# Walkthrough: EarthWorks → QGIS with GUI fallback + Python notebook import

**Target:** QGIS
**Default:** QGIS can stream COG/FGB via HTTPS. For restricted fixtures or institutional firewalls, download via EarthWorks GUI.

## Part 1 – Get data via EarthWorks GUI when HTTPS streaming is not possible
1. Open EarthWorks at https://earthworks.stanford.edu
2. Search for fixture PURL, e.g. `bb223nv3920` *GeoTIFF EPSG::32735* or `hf224mw4004` *PMTiles*.
3. Open item record, verify `https://purl.stanford.edu/{purl_id}`.
4. Click **Download** → **ZIP archive of all files**.
5. Save to `~/Downloads/{purl_id}.zip` and unzip to `data/{purl_id}/`.
6. In QGIS: Layer > Add Layer > Add Vector/Raster Layer > Add from local folder.

For unrestricted data, you can also add directly via HTTP(S):
* Layer > Add Layer > Add Raster Layer > Protocol HTTP(S) → `https://stacks.stanford.edu/file/{purl_id}/{filename}.tif`
* Layer > Add Layer > Add Vector Layer > Protocol HTTP(S) → `https://stacks.stanford.edu/file/{purl_id}/{filename}.fgb` or `.geojson`

## Part 2 – First notebook cell: import & ready to use
Paste this whole cell into a new Jupyter notebook. Edit `purl_id`, `use_local`, and file names.

```python
# Install dependencies quietly
!pip install -q geopandas rasterio fiona shapely pyproj

import pathlib, zipfile
import geopandas as gpd
import rasterio

# --- USER SETTINGS ---
purl_id = "bb223nv3920"  # change to your fixture PURL
use_local = True  # True = load from EarthWorks GUI download, False = stream via HTTPS
# For local load
shape_name = None  # e.g. "layer"
raster_name = "bb223nv3920.tif"  # set for raster
# For streaming
stacks_url = f"https://stacks.stanford.edu/file/{purl_id}/{raster_name}"

if use_local:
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
    
    if raster_name:
        tif_path = next(extract_dir.rglob(raster_name), None)
        if tif_path:
            with rasterio.open(tif_path) as src:
                print(src.meta)
                arr = src.read(1)
            print("Array shape:", arr.shape)
    if shape_name:
        shp_path = next(extract_dir.rglob(f"{shape_name}*.shp"), None)
        if shp_path:
            gdf = gpd.read_file(shp_path)
            print(gdf.head())
            gdf
else:
    # Stream via HTTPS
    with rasterio.open(stacks_url) as src:
        print(src.meta)
        arr = src.read(1)
    print("Array shape:", arr.shape)

print("Preservation PURL:", f"https://purl.stanford.edu/{purl_id}")
```

## Notes
- Ensure GDAL built with curl support for HTTPS streaming.
- Restricted fixtures require authenticated SDR session; use GUI download.
- Cite PURL/DOI in publications.
