# Walkthrough: EarthWorks → GeoLibré with GUI fallback + Python notebook import

**Target:** GeoLibré
**Default:** Browser-based GIS streaming COG/FGB/PMTiles via HTTPS. For restricted data, download via EarthWorks GUI.

## Part 1 – Get data via EarthWorks GUI when HTTPS streaming is not possible
1. Open EarthWorks at https://earthworks.stanford.edu
2. Search for fixture PURL, e.g. `hf224mw4004` *PMTiles many layers* or `bb223nv3920` *GeoTIFF*.
3. Open item record, verify `https://purl.stanford.edu/{purl_id}`.
4. Click **Download** → **ZIP archive of all files**.
5. Save to `~/Downloads/{purl_id}.zip` and unzip to `data/{purl_id}/`.
6. GeoLibré can open local files via file upload or stream via HTTPS if allowed:
   * Add Data > URL → `https://stacks.stanford.edu/file/{purl_id}/{filename}.tif`
   * For local copy, use Add Data > Local File.

## Part 2 – First notebook cell: import & ready to use
Paste this whole cell into a new Jupyter notebook. Edit `purl_id` and file names.

```python
# Install dependencies quietly
!pip install -q geopandas rasterio fiona shapely pyproj

import pathlib, zipfile
import geopandas as gpd
import rasterio

# --- USER SETTINGS ---
purl_id = "hf224mw4004"  # change to your fixture PURL
use_local = True  # True = load from EarthWorks GUI download
shape_name = None  # e.g. "layer"
raster_name = None  # e.g. "hf224mw4004.tif"
vector_name = "data.fgb"  # example FGB name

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
    
    # Load vector
    if vector_name:
        vec_path = next(extract_dir.rglob(vector_name), None)
        if vec_path:
            gdf = gpd.read_file(vec_path)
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
else:
    # Stream example
    stacks_url = f"https://stacks.stanford.edu/file/{purl_id}/{raster_name or vector_name}"
    print("Streaming URL:", stacks_url)
    # Example rasterio open
    # with rasterio.open(stacks_url) as src: ...

print("Preservation PURL:", f"https://purl.stanford.edu/{purl_id}")
```

## Notes
- Browser CORS must be allowed by Stacks for direct URL loading.
- Restricted fixtures require authenticated session; use GUI download.
- Save GeoLibré project JSON for reproducibility and cite PURL.
