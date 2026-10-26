# EarthWorks Use Cases & Personas
## Connecting Code Snippets Directly to Stanford Digital Repository Preservation

This document maps the spectrum of teaching and learning roles at Stanford University who use or learn to use code in research computing, with emphasis on direct access to preserved data via PURL / DOI / permanent URLs.

All examples reference `metadata/fixtures.yml` PURLs and the `cloud_opt_snippets/` Python/R code. Code snippets provide transparent, reproducible connections to preserved objects in Stanford Digital Repository.

---

## Personas

### 1. Undergraduate Learner – GIS Foundations with ArcGIS Online
**Name:** Maya Chen, Sophomore, Earth Systems
**Context:** First GIS course, no coding background, uses ArcGIS Online for assignments.

**Goals:** Access real Stanford data, learn map creation, understand citation.

**User Stories:**
1. **First map assignment.** Maya needs a shapefile of Bay Area watersheds. She uses the `arcgis_pro.md` walkthrough to download `cr288qn9438` via Stacks, uploads to ArcGIS Online, and cites PURL `https://purl.stanford.edu/cr288qn9438` in her report. The permanent URL ensures reproducibility.
2. **COG visualization.** Using the `python_read_geotiff_cog.py` snippet as a reference, Maya understands that COGs are streamed via HTTP. She downloads `bb223nv3920` and uploads to ArcGIS Online to create an imagery layer.
3. **Citation practice.** Instructor requires DOI/PURL citation. Maya learns to pull metadata via `https://purl.stanford.edu/{id}.xml` and records preservation URL.
4. **Peer review.** Maya shares her ArcGIS Online item link with classmates, both pointing to the same preserved object.
5. **Reflection.** Maya documents data provenance: Stanford Digital Repository > PURL > Stacks file.

### 2. Undergraduate Learner – QGIS Coding Introduction
**Name:** Jamal Ortiz, Junior, CS + Geography
**Context:** Learning Python for geospatial, wants open-source tools.

**Goals:** Stream data without download, learn geopandas.

**User Stories:**
1. **Stream GeoJSON.** Jamal uses `python_read_vector_geojson_wfs.py` to stream `nz577hv6134` via `gpd.read_file(url)`. He sees the data connects directly to preserved PURL.
2. **QGIS HTTP layer.** Following `qgis.md`, Jamal adds `https://stacks.stanford.edu/file/{purl}/data.geojson` as HTTP layer in QGIS. No download needed.
3. **Code transparency.** He modifies snippet to print `gdf.crs` and `gdf.geom_type.unique()` to understand data.
4. **Lab notebook.** Jamal saves script with PURL in comments for reproducibility.
5. **Comparison.** He compares streaming vs downloading for `bb021mm7809` restricted GeoTIFF, noting access control.

### 3. Graduate Student – Remote Sensing Research
**Name:** Priya Nair, PhD Candidate, Environmental Science
**Context:** Research computing, Python/R pipelines, needs reproducible AOIs.

**Goals:** Reproducible cloud-optimized access to imagery.

**User Stories:**
1. **COG AOI extraction.** Priya uses `python_read_geotiff_cog.py` to open `bb223nv3920` via rasterio windowed read. She references PURL in methods section.
2. **Batch processing.** She loops over fixtures `bb223nv3920`, `bb021mm7809`, `kq996gp6880` to compute NDVI, logging PURL for each.
3. **Preservation citation.** Paper cites PURL and DOI; reviewers can re-run code against preserved files.
4. **R alternative.** She tests `r_read_geotiff_cog.R` with terra for comparison.
5. **Version control.** She stores PURL IDs in YAML config, not local paths.

### 4. Graduate Student – Digital Humanities Mapping
**Name:** Alex Kim, MA, History
**Context:** Maps historical collections, limited coding.

**Goals:** Embed maps, understand IIIF.

**User Stories:**
1. **IIIF map embed.** Alex uses Embed API snippet to embed `bb013fz9675` IIIF map with georeference annotation in Omeka.
2. **PMTiles storytelling.** Using `python_read_pmtiles.py` for `hf224mw4004`, Alex builds a StoryMap with vector tiles.
3. **Metadata harvesting.** He pulls `https://purl.stanford.edu/{id}.mods` to get bibliographic citation.
4. **QGIS for georeferencing.** Following `qgis.md`, he streams COG in QGIS for georeferencing checks.
5. **Teaching demo.** Alex prepares a 5-minute demo for undergrads showing direct PURL to map.

### 5. Postdoc – Research Data Pipeline & AOIs
**Name:** Dr. Luis Ramirez, Postdoc, Earth Sciences
**Context:** Builds automated pipelines for multi-source data ingestion.

**Goals:** Insert spatial data as AOIs for grabbing other data, preserve provenance.

**User Stories:**
1. **AOI pipeline.** Luis uses `python_read_vector_geojson_wfs.py` to fetch `cr288qn9438` polygons as AOIs, then clips Sentinel-2 COGs. PURL is logged in pipeline metadata.
2. **PMTiles AOIs.** He streams `hf224mw4004` PMTiles via Python client to define study regions for API queries.
3. **Reproducible workflow.** Pipeline config stores PURLs, not file paths, ensuring data is pulled from preservation repository.
4. **Restricted data handling.** For `bb099zb1450` restricted shapefile, pipeline checks auth before download.
5. **Publication package.** He bundles code snippets + PURL list for reproducibility package.

### 6. Faculty – Instructor & Lab Designer
**Name:** Prof. Elena Morozova, Geography
**Context:** Designs workshops for SGC, integrates EarthWorks.

**Goals:** Create step-by-step walkthroughs, emphasize preservation.

**User Stories:**
1. **Workshop design.** Uses `walkthroughs/qgis.md` and `walkthroughs/arcgis_pro.md` to create labs.
2. **Code transparency.** She adopts `cloud_opt_snippets/` Python examples with `pip install -q` and inline code docs for beginners.
3. **Preservation emphasis.** Labs require students to cite PURL and DOI, explain permanent URL.
4. **Assessment.** Students submit notebooks showing direct Stacks URL access.
5. **Curriculum integration.** She links fixtures.yml to course module on cloud-optimized formats.

### 7. Staff – Data Librarian / SGC Support
**Name:** Jordan Lee, Stanford Geospatial Center
**Context:** Supports researchers, manages data access.

**Goals:** Ensure best practices for preservation linking.

**User Stories:**
1. **Consultation.** Jordan guides researcher to use PURL not local copy.
2. **Snippet curation.** He maintains `cloud_opt_snippets/` for transparent strategies using common libraries: rasterio, geopandas, terra, sf.
3. **Access control.** He notes restricted fixtures require authorized SDR session.
4. **Training materials.** He builds slides from walkthroughs for ArcGIS Pro/Online/QGIS/GeoLibré.
5. **Metrics.** He tracks PURL usage from code notebooks to demonstrate preservation impact.

---

## Research-Based Use Cases Summary

* **Preservation-first access:** All personas connect via PURL / DOI / permanent URL to Stanford Digital Repository, not ad-hoc copies.
* **Code as provenance:** Snippets embed PURL IDs, making data lineage explicit.
* **Transparent strategies:** Common libraries `rasterio`, `geopandas`, `terra`, `sf`, `pmtiles` are used consistently.
* **Teaching spectrum:** From no-code ArcGIS Online upload to postdoc pipeline automation.

These personas and stories can be used to develop targeted tutorials, assessments, and support materials for EarthWorks integration across Stanford teaching and research.
