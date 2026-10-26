"""
GeoJSON / WFS vector reader example
EarthWorks fixtures: GeoJSON points nz577hv6134, lines yt111kw1413, polygons ch787ty4618
Shapefile polygons cr288qn9438
"""
# Install dependencies quietly for beginning users
import subprocess, sys
subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "geopandas", "requests"])

import geopandas as gpd
import requests

PURL_ID = "nz577hv6134"

def read_geojson_from_stacks(purl_id, filename="data.geojson"):
    # `url` is the Stacks file URL for the GeoJSON
    url = f"https://stacks.stanford.edu/file/{purl_id}/{filename}"
    print(f"Reading GeoJSON from {url}")
    # `gpd.read_file()` can read remote files via HTTP(S)
    gdf = gpd.read_file(url)
    print(gdf.head())
    print(f"CRS: {gdf.crs}")
    print(f"Geometry types: {gdf.geom_type.unique()}")
    return gdf

def read_wfs_vector(druid_id):
    geoserver_url = "https://geowebservices.stanford.edu/geoserver/wfs"
    params = {
        "service": "WFS",
        "version": "1.0.0",
        "request": "GetFeature",
        "typeName": f"druid:{druid_id}",
        "outputFormat": "application/json"
    }
    url = f"{geoserver_url}?{'&'.join(f'{k}={v}' for k,v in params.items())}"
    print(f"Reading WFS from {url}")
    gdf = gpd.read_file(url)
    print(gdf.head())
    return gdf

if __name__ == "__main__":
    print("Example fixtures:")
    print("GeoJSON points:", "nz577hv6134")
    print("Shapefile polygons:", "cr288qn9438")
