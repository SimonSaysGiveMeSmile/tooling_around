"""
Cloud-optimized GeoTIFF / COG reader example
Uses EarthWorks fixtures: GeoTIFF (EPSG::32735) purl bb223nv3920
"""
# Install dependencies quietly for beginning users
import subprocess, sys
subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "rasterio", "requests"])

import requests
import rasterio
from rasterio.windows import Window

PURL_ID = "bb223nv3920"
# `OBJECT_URL` is the Stacks object page for the PURL
OBJECT_URL = f"https://stacks.stanford.edu/object/{PURL_ID}"

def download_and_open_geotiff(purl_id):
    # `cog_url` points to the actual COG file on Stacks
    # Replace `your-file.tif` with the real filename from PURL metadata
    cog_url = f"https://stacks.stanford.edu/file/{purl_id}/your-file.tif"
    
    print(f"Opening COG via rasterio from {cog_url}")
    # `rasterio.open()` can read remote files via HTTPS with range requests
    with rasterio.open(cog_url) as src:
        print(f"CRS: {src.crs}")
        print(f"Bounds: {src.bounds}")
        print(f"Shape: {src.shape}")
        # `Window` allows partial reads for cloud-optimized files
        window = Window(col_off=0, row_off=0, width=256, height=256)
        data = src.read(1, window=window)
        print(f"Data stats: min={data.min()}, max={data.max()}, mean={data.mean():.2f}")

if __name__ == "__main__":
    # NOTE: Replace `cog_url` with actual file name discovered via PURL metadata
    print("Example for EarthWorks GeoTIFF fixture")
    print("PURL:", PURL_ID)
    print("See fixtures.yml for other GeoTIFF examples: bb021mm7809, kq996gp6880")
