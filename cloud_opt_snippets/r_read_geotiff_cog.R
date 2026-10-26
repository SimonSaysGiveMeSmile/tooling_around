# Cloud-optimized GeoTIFF reader in R
# EarthWorks fixture: GeoTIFF (EPSG::32735) purl bb223nv3920

library(terra)
library(httr)

purl_id <- "bb223nv3920"
# Discover file name via PURL .xml in production
# Example stacks file URL
tif_url <- paste0("https://stacks.stanford.edu/file/", purl_id, "/your-file.tif")

cat("Opening GeoTIFF/COG from", tif_url, "\n")
# terra can open remote files via URL
r <- rast(tif_url)
print(r)
plot(r)
cat("CRS:", crs(r), "\n")
cat("Extent:", ext(r), "\n")

# Other fixtures: bb021mm7809, kq996gp6880
