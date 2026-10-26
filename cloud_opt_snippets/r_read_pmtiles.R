# PMTiles reader in R
# EarthWorks fixture: PMTiles many layers purl hf224mw4004

# R PMTiles support via `pmtiles` package or via `sf` + HTTP range requests
# Example using curl to fetch and then read with sf

library(sf)
library(httr)

purl_id <- "hf224mw4004"
pmtiles_url <- paste0("https://stacks.stanford.edu/file/", purl_id, "/data.pmtiles")

cat("PMTiles URL:", pmtiles_url, "\n")
# In practice use an R PMTiles client to stream tiles
# For demo, show download approach
# download.file(pmtiles_url, destfile = "data.pmtiles")

# Once local, tiles can be extracted with pmtiles tools
cat("See python_read_pmtiles.py for full PMTiles client usage.\n")
