"""
PMTiles vector reader example
EarthWorks fixture: PMTiles many layers purl hf224mw4004
"""
# Install dependencies quietly for beginning users
import subprocess, sys
subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "pmtiles", "requests"])

import requests
from pmtiles import PMTiles

PURL_ID = "hf224mw4004"

def open_pmtiles(purl_id):
    # `pmtiles_url` is the Stacks file URL for the PMTiles archive
    pmtiles_url = f"https://stacks.stanford.edu/file/{purl_id}/data.pmtiles"
    print(f"Opening PMTiles from {pmtiles_url}")
    
    # `PMTiles()` creates a client that can stream via HTTP
    store = PMTiles(pmtiles_url)
    metadata = store.get_metadata()
    print("Metadata:", metadata)
    
    # `get_tile(z, x, y)` returns raw tile bytes
    tile = store.get_tile(0, 0, 0)
    print(f"Sample tile length: {len(tile)} bytes")
    return store

if __name__ == "__main__":
    print("Example for EarthWorks PMTiles fixture")
    print("PURL:", PURL_ID)
