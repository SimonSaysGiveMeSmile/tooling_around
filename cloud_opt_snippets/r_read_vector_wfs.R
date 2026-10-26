# Vector reader in R via WFS / GeoJSON
# EarthWorks fixtures: GeoJSON points nz577hv6134, Shapefile polygons cr288qn9438

library(sf)
library(ggplot2)

# WFS example
druid_id <- "vx572wx7854"
wfs_url <- paste0(
  "https://geowebservices.stanford.edu/geoserver/wfs?service=WFS&version=1.0.0&request=GetFeature&typeName=druid:", druid_id, "&outputFormat=application/json"
)

cat("Reading WFS:", wfs_url, "\n")
wfs_layer <- st_read(wfs_url)
print(st_summary(wfs_layer))
plot(wfs_layer)

# GeoJSON direct from stacks
# purl_id <- "nz577hv6134"
# geojson_url <- paste0("https://stacks.stanford.edu/file/", purl_id, "/data.geojson")
# gdf <- st_read(geojson_url)
