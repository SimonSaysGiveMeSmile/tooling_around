# EarthWorks Use Cases & Personas
## Connecting Code Snippets Directly to Stanford Digital Repository Preservation

This document maps the spectrum of teaching and learning roles at Stanford University who use or learn to use code in research computing, with emphasis on direct access to preserved data via PURL / DOI / permanent URLs.

All examples reference `/Users/maples/Github/tooling_around/metadata/fixtures.yml` PURLs and the `geolibre_python/walkthroughs/` Python/R code. Code snippets provide transparent, reproducible connections to preserved objects in Stanford Digital Repository.

---

## Personas

### 1. Undergraduate Learner – GIS Foundations with ArcGIS Online
**Name:** Maya Chen, Sophomore, Earth Systems
**Context:** First GIS course, no coding background, uses ArcGIS Online for assignments.

**Goals:** Access real Stanford data, learn map creation, understand citation.

**User Stories:**
1. **First map assignment.** Maya needs a shapefile of Bay Area watersheds. She uses the `arcgis_online.md` walkthrough to download `cr288qn9438` via Stacks, uploads to ArcGIS Online, and cites PURL `https://purl.stanford.edu/cr288qn9438` in her report. The permanent URL ensures reproducibility.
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
2. **Code transparency.** She adopts `geolibre_python/walkthroughs/` Python examples with `pip install -q` and inline code docs for beginners.
3. **Preservation emphasis.** Labs require students to cite PURL and DOI, explain permanent URL.
4. **Assessment.** Students submit notebooks showing direct Stacks URL access.
5. **Curriculum integration.** She links fixtures.yml to course module on cloud-optimized formats.

### 7. Staff – Data Librarian / SGC Support
**Name:** Jordan Lee, Stanford Geospatial Center
**Context:** Supports researchers, manages data access.

**Goals:** Ensure best practices for preservation linking.

**User Stories:**
1. **Consultation.** Jordan guides researcher to use PURL not local copy.
2. **Snippet curation.** He maintains `geolibre_python/walkthroughs/` for transparent strategies using common libraries: rasterio, geopandas, terra, sf.
3. **Access control.** He notes restricted fixtures require authorized SDR session.
4. **Training materials.** He builds slides from walkthroughs for ArcGIS Pro/Online/QGIS/GeoLibré.
5. **Quality assurance.** He reviews student submissions to ensure proper citation and data provenance.

### 8. Research Computing Specialist – Data Engineering
**Name:** Dr. Sarah Patel, Research Computing, Earth Sciences
**Context:** Builds data pipelines, manages HPC resources.

**Goals:** Optimize data access, ensure reproducibility across compute environments.

**User Stories:**
1. **Pipeline optimization.** Sarah uses `geolibre_python/walkthroughs/` notebooks to create HPC-compatible data access patterns.
2. **Batch processing.** She creates scripts that loop over multiple PURLs from fixtures.yml for parallel processing.
3. **Reproducibility.** Her pipelines store PURLs in metadata, ensuring results can be reproduced years later.
4. **Access management.** She implements authentication checks for restricted fixtures before data access.
5. **Documentation.** She documents data provenance in pipeline metadata for compliance.

### 9. Teaching Assistant – GIS Course Support
**Name:** Michael Zhang, Graduate TA, Geography
**Context:** Supports undergraduate GIS courses, troubleshoots student issues.

**Goals:** Provide clear instructions, ensure students understand data provenance.

**User Stories:**
1. **Lab preparation.** Michael uses `geolibre_python/walkthroughs/shapefile-points/shapefile-points.ipynb` to prepare lab exercises.
2. **Student support.** He helps students troubleshoot connection issues and understand PURL vs local paths.
3. **Code review.** He reviews student notebooks to ensure proper citation and data access patterns.
4. **Workshop facilitation.** He leads workshops on cloud-optimized formats using walkthrough examples.
5. **Assessment.** He evaluates student understanding of preservation concepts through code submissions.

### 10. Independent Researcher – Citizen Science
**Name:** David Thompson, Independent Researcher, Urban Planning
**Context:** Community-based research, limited technical background.

**Goals:** Access public data, create accessible visualizations.

**User Stories:**
1. **Data discovery.** David finds EarthWorks datasets via `https://earthworks.stanford.edu/` and uses PURLs for citation.
2. **Simple visualization.** He uses `geolibre_python/walkthroughs/geojson-points/geojson-points.ipynb` to create simple maps.
3. **Community sharing.** He shares maps with community groups, citing Stanford Digital Repository.
4. **Data literacy.** He teaches community members about data provenance and preservation.
5. **Collaboration.** He collaborates with Stanford researchers, using PURLs to share data access patterns.

---

## Research-Based Use Cases

### Use Case 1: Undergraduate Learning ArcGIS Online
**Persona:** Maya Chen (Undergraduate Learner)
**Role:** GIS Foundations with ArcGIS Online
**User Story:** First map assignment using preserved Stanford data

**Scenario:**
Maya is taking her first GIS course and needs to create a map of Bay Area watersheds for her first assignment. She has no coding background but is comfortable using web interfaces.

**Steps:**
1. Follow `walkthroughs/arcgis_online.md` to download shapefile `cr288qn9438`
2. Upload to ArcGIS Online via My Content
3. Style the layer and create a basic map
4. Add citation to map: "Data source: Stanford Digital Repository, PURL: https://purl.stanford.edu/cr288qn9438"

**Learning Outcomes:**
- Understands data provenance and preservation
- Learns to cite academic data properly
- Gains confidence with GIS software
- Practices permanent URL citation

**Code Snippet Connection:**
The `arcgis_online.md` walkthrough provides step-by-step instructions that Maya can follow without needing to write code. The walkthrough emphasizes PURL citation throughout.

---

### Use Case 2: Graduate Student Remote Sensing Analysis
**Persona:** Priya Nair (Graduate Student)
**Role:** Remote Sensing Research
**User Story:** Reproducible cloud-optimized access to imagery for NDVI analysis

**Scenario:**
Priya is analyzing vegetation change over time using Landsat COGs. She needs to access multiple time periods and compute NDVI indices.

**Steps:**
1. Use `python_read_geotiff_cog.py` to open `bb223nv3920` via rasterio
2. Create batch processing script to loop over multiple COGs
3. Log PURLs in metadata for each time period
4. Reference PURLs in paper methods section

**Learning Outcomes:**
- Understands cloud-optimized format benefits
- Implements reproducible research practices
- Manages multiple data sources efficiently
- Documents data provenance for publication

**Code Snippet Connection:**
The `python_read_geotiff_cog.py` snippet provides a template that Priya can modify for her specific analysis. The inline comments help her understand each step.

---

### Use Case 3: Postdoc AOI Pipeline Development
**Persona:** Dr. Luis Ramirez (Postdoc)
**Role:** Research Data Pipeline & AOIs
**User Story:** Insert spatial data as AOIs for grabbing other data

**Scenario:**
Dr. Ramirez is building an automated pipeline that uses Stanford shapefiles as areas of interest (AOIs) to clip larger satellite imagery datasets.

**Steps:**
1. Use `python_read_vector_geojson_wfs.py` to fetch `cr288qn9438` polygons
2. Use polygons as AOIs to clip Sentinel-2 imagery
3. Log PURLs in pipeline metadata
4. Handle restricted data authentication

**Learning Outcomes:**
- Implements automated data workflows
- Manages restricted data access
- Ensures reproducibility across runs
- Documents data provenance

**Code Snippet Connection:**
The `python_read_vector_geojson_wfs.py` snippet provides a WFS-based approach that Dr. Ramirez can integrate into his larger pipeline. The code is self-sufficient and can be pasted directly into his notebook.

---

### Use Case 4: Faculty Workshop Design
**Persona:** Prof. Elena Morozova (Faculty)
**Role:** Instructor & Lab Designer
**User Story:** Create step-by-step walkthroughs emphasizing preservation

**Scenario:**
Prof. Morozova is designing a new GIS workshop for undergraduate students. She wants to emphasize data preservation and proper citation.

**Steps:**
1. Use `walkthroughs/qgis.md` and `walkthroughs/arcgis_pro.md` as lab templates
2. Adopt `geolibre_python/walkthroughs/` Python examples with `pip install -q`
3. Require students to cite PURL and DOI in assignments
4. Create assessment rubric based on code submissions

**Learning Outcomes:**
- Students learn preservation-first approach
- Code is transparent and reproducible
- Proper citation practices are reinforced
- Assessment is based on actual code work

**Code Snippet Connection:**
The walkthrough notebooks provide ready-to-use lab materials that Prof. Morozova can adapt for her course. The inline comments make the code accessible to beginners.

---

### Use Case 5: Research Computing Specialist Pipeline Optimization
**Persona:** Dr. Sarah Patel (Research Computing Specialist)
**Role:** Data Engineering
**User Story:** Optimize data access for HPC environments

**Scenario:**
Dr. Patel is building data pipelines that run on HPC clusters. She needs to ensure data access patterns are efficient and reproducible.

**Steps:**
1. Use `geolibre_python/walkthroughs/` notebooks to create HPC-compatible patterns
2. Create batch processing scripts that loop over multiple PURLs
3. Implement authentication checks for restricted fixtures
4. Document data provenance in pipeline metadata

**Learning Outcomes:**
- Optimizes data access for high-performance computing
- Ensures reproducibility across compute environments
- Manages authentication for restricted data
- Documents data provenance for compliance

**Code Snippet Connection:**
The walkthrough notebooks provide templates that Dr. Patel can adapt for HPC environments. The quiet install option and inline comments make the code suitable for production deployment.

---

### Use Case 6: Teaching Assistant Lab Support
**Persona:** Michael Zhang (Teaching Assistant)
**Role:** GIS Course Support
**User Story:** Provide clear instructions and troubleshoot student issues

**Scenario:**
Michael is a graduate TA supporting an undergraduate GIS course. He needs to prepare lab exercises and help students troubleshoot issues.

**Steps:**
1. Use `geolibre_python/walkthroughs/shapefile-points/shapefile-points.ipynb` to prepare lab exercises
2. Help students troubleshoot connection issues
3. Review student notebooks for proper citation
4. Lead workshops on cloud-optimized formats

**Learning Outcomes:**
- Students understand data provenance
- Troubleshooting skills are developed
- Proper citation practices are reinforced
- Code review skills are practiced

**Code Snippet Connection:**
The walkthrough notebooks provide ready-to-use lab materials that Michael can adapt for his course. The self-sufficient code allows students to run it directly after copying.

---

## Summary

This document maps the spectrum of teaching and learning roles at Stanford University who use or learn to use code in research computing. All personas emphasize the importance of:

1. **Preservation First** - Always reference the PURL for data provenance and citation
2. **Code Transparency** - Use common libraries with inline comments for beginners
3. **Reproducibility** - Store PURLs in metadata, not local paths
4. **Access Control** - Handle restricted data appropriately
5. **Educational Value** - Create step-by-step tutorials that emphasize best practices

The code snippets in `geolibre_python/walkthroughs/` provide the foundation for creating reproducible, preservation-aware workflows across all these roles.

<EOF>