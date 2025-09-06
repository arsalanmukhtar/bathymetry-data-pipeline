# Terms of Reference (ToR)  
**Project Title:**  
Global Bathymetry Data Processing and GDAL-based Tile/Contour Pipeline  

---

## 1. Objective  
A Python-based geospatial processing pipeline that:  
- Downloads global bathymetry and elevation data from GEBCO.  
- Generates raster tiles in configurable formats using GDAL.  
- Produces contour isolines at configurable intervals, exported as FlatGeobuf or GeoJSONSeq.  
- Runs independently of ArcGIS/QGIS and is fully based on GDAL and open-source Python libraries.  

---

## 2. Scope of Work  

### 2.1 Data Acquisition  
- Automating the download of GEBCO bathymetry data in GeoTIFF or NetCDF format.  
- Storing and reuse of downloaded data locally for optimization and efficiency.  
- Providing CLI access via `download-data`.  

### 2.2 Raster Tileset Generation (GDAL)  
- Input: GeoTIFF or NetCDF.  
- Output: raster tile pyramid in standard XYZ tiling scheme.  
- Implemented via `gdal2tiles` (Python API or CLI).  
- Configurable options:  
  - Tile size: **256x256, 512x512 (default), 1024x1024**  
  - Image format: **PNG (default), WebP, JPG**  
  - Bit depth: **32-bit float (default), 16-bit, 12-bit**  
- Provide CLI access via `generate-tiles`.  

### 2.3 Contour Line Generation (GDAL)  
- Input: GeoTIFF or NetCDF.  
- Use `gdal.ContourGenerate` to extract isolines.  
- Configurable contour interval (**default: 200m**).  
- Output format:  
  - **FlatGeobuf (`.fgb`)**  
  - **GeoJSONSeq (`.geojsons`)**  
- Each feature must include an `interval` property.  
- Provide CLI access via `generate-contours`.  

---

## 3. Technical Requirements  
- Python-based implementation using:  
  - `osgeo.gdal` (GDAL Python bindings)  
  - `click` (for CLI)  
  - `requests` (for downloads)  
- Modular, documented, and testable code.  
- Commands exposed via CLI:  
  - `download-data`  
  - `generate-tiles`  
  - `generate-contours`  
- Include **Dockerfile** for reproducible execution.  
- Repository hosted on GitHub with CI (linting + tests).  

---

## 4. Deliverables  
- GitHub repository with:  
  - Python package source code.  
  - Dockerfile and instructions.  
  - README with setup + usage.  
  - Example dataset and usage workflow.  
- Continuous Integration (CI) for code checks.  
- Sample test cases for each module.  

---

## 5. Payment & Delivery  
- Price: **100 EUR per milestone**.  
- Payment milestones:  
  1. Data acquisition module (`download-data`).  
  2. Raster tiling module (`generate-tiles`).  
  3. Contour generation module (`generate-contours`).  
  4. Documentation, Docker, and CI integration.  

---

## 6. Exclusions  
- No use of ArcGIS or QGIS.  
- No proprietary software dependencies.  
- Only GDAL and open-source Python ecosystem.  


---
---
---


# Project Milestones  

## 🚀 Milestone 1 – Project Setup & Data Acquisition  
**Deliverables:**  
- GitHub repository initialized with `pyproject.toml` or `setup.py`.  
- Basic project structure (`src/`, `tests/`, `docker/`, etc.).  
- CLI command `download-data` to:  
  - Fetch GEBCO datasets (GeoTIFF/NetCDF).  
  - Store in a local cache folder.  
  - Verify checksum / file size to avoid re-downloading.  
- Documentation: instructions on running the downloader.  
- ✅ Test: Run `python main.py download-data --output ./data/` and confirm file is downloaded.  

---

## 🚀 Milestone 2 – Raster Tiling (GDAL-based)  
**Deliverables:**  
- CLI command `generate-tiles` to:  
  - Read input raster (GeoTIFF/NetCDF).  
  - Generate raster tiles using GDAL (`gdal2tiles`).  
  - Configurable tile size: 256, 512 (default), 1024.  
  - Configurable format: PNG (default), JPG, WebP.  
  - Configurable precision: 32-bit float (default), 16-bit, 12-bit.  
  - Output in XYZ folder scheme (`z/x/y.format`).  
- Dockerfile with GDAL installed and functional.  
- ✅ Test: Run `python main.py generate-tiles input.tif ./tiles/ --tilesize=512 --format=PNG`.  

---

## 🚀 Milestone 3 – Contour Extraction (GDAL-based)  
**Deliverables:**  
- CLI command `generate-contours` to:  
  - Read raster input.  
  - Use `gdal.ContourGenerate` to generate contour isolines.  
  - Configurable interval (default 200m).  
  - Output format selectable: FlatGeobuf (`.fgb`), GeoJSONSeq (`.geojsons`).  
  - Each contour feature includes `interval` property.  
- ✅ Test: Run `python main.py generate-contours input.tif ./contours.fgb --interval=200`.  

---

## 🚀 Milestone 4 – Documentation, CI/CD & Final Packaging  
**Deliverables:**  
- Complete README with usage examples for each CLI command.  
- Dockerfile finalized for end-to-end runs.  
- GitHub Actions (CI) workflow:  
  - Run linting (`black`, `flake8`).  
  - Run unit tests (`pytest`).  
- Basic tutorial in README (download → tiles → contours).  
- ✅ Test: Clone repo, run Docker container, produce tiles & contours in one go.  

---

## 💰 Pricing per Milestone  
- Milestone 1: **100 EUR**  
- Milestone 2: **100 EUR**  
- Milestone 3: **100 EUR**  
- Milestone 4: **100 EUR**  

**Total: 400 EUR**  

---

## 📌 Note  
This phased approach ensures that you will have a working and testable pipeline after each milestone.  
By the end of the project, you will have:  
- A reproducible, GDAL-based workflow for downloading, tiling, and contouring bathymetry data.  
- Clear CLI commands that are easy to integrate into your **Dagster pipeline**.  
- A Dockerized, CI-tested GitHub repository that guarantees long-term maintainability.  

This setup is designed to minimize risk, ensure transparency at each stage, and give you a flexible and production-ready geospatial pipeline.  