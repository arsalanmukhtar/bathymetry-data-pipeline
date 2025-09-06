# 🌊 Bathy Pipeline

A **Python-based pipeline** for processing **global bathymetry data** (GEBCO) with **GDAL**.

---

## ✨ Features

- 📥 **Download GEBCO bathymetry dataset** from official sources
- 🗺️ **Generate raster tiles** in XYZ scheme for web mapping
- 📐 **Generate contour isolines** (FlatGeobuf or GeoJSONSeq)
- 🔓 **100% open-source**, GDAL-based, no ArcGIS/QGIS required
- ⚡ **Fully automated** pipeline with single command execution

---

## 🔧 Prerequisites

- **Ubuntu** (or WSL Ubuntu on Windows)
- **Python 3.8+**
- **GDAL >= 3.2**
- **Internet access**
- **At least 10 GB** free disk space

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or navigate to project directory
cd pipeline_project/

# Install the package
pip install -e .

# Verify installation
bathy-pipeline --help
```

### 2. Run Complete Pipeline

```bash
# Full automated pipeline
python run.py \
    --url "https://dap.ceda.ac.uk/bodc/gebco/global/gebco_2025/ice_surface_elevation/netcdf/gebco_2025.zip?download=1" \
    --data-dir ./data \
    --tiles-dir ./tiles \
    --contours-dir ./contours \
    --tilesize 512 \
    --precision 32 \
    --tileformat PNG \
    --interval 200
```

---

## 📋 Pipeline Stages

The pipeline consists of **3 main stages** that can be run individually or together:

### 🔄 Stage 1: Download Data
```bash
bathy-pipeline download --output-dir ./data
```
**What it does:**
- Downloads GEBCO dataset from specified URL
- Extracts ZIP files automatically
- Validates data integrity

### 🗺️ Stage 2: Generate Tiles
```bash
bathy-pipeline tiles --input-file ./data/GEBCO_2025.nc --output-dir ./tiles
```
**What it does:**
- Converts bathymetry data to web-compatible tiles
- Generates XYZ tile scheme
- Handles 32-bit → 8-bit scaling
- Creates multiple zoom levels

### 📐 Stage 3: Generate Contours
```bash
bathy-pipeline contours --input-file ./data/GEBCO_2025.nc --output-dir ./contours
```
**What it does:**
- Generates contour isolines at specified intervals
- Outputs in FlatGeobuf (.fgb) and GeoJSONSeq (.geojsons)
- Clips to valid coordinate ranges
- Optimizes for web display

---

## ⚙️ Configuration Parameters

| Parameter | Description | Default | Options |
|-----------|-------------|---------|----------|
| `--url` | GEBCO dataset URL | **Required** | NetCDF, GeoTIFF, or ZIP |
| `--data-dir` | Downloaded data storage | `./data` | Any valid path |
| `--tiles-dir` | Raster tiles output | `./tiles` | Any valid path |
| `--contours-dir` | Contour vectors output | `./contours` | Any valid path |
| `--tilesize` | Tile size in pixels | `512` | 256, 512, 1024 |
| `--precision` | Tile bit precision | `32` | 32, 16, 12 |
| `--tileformat` | Tile image format | `PNG` | PNG, JPG, WEBP |
| `--interval` | Contour interval (meters) | `200` | Any positive number |

---

## 📁 Output Structure

After running the pipeline, your directory will look like:

```
pipeline_project/
├── data/           # 📥 Downloaded GEBCO files
│   ├── GEBCO_2025.nc
│   └── metadata.json
├── tiles/          # 🗺️ Raster tiles (XYZ scheme)
│   ├── 0/
│   ├── 1/
│   └── ...
├── contours/       # 📐 Contour vector files
│   ├── GEBCO_2025.fgb      # FlatGeobuf format
│   └── GEBCO_2025.geojsons # GeoJSONSeq format
└── ...
```

---

## 🔍 Usage Examples

### Basic Usage
```bash
# Simple run with defaults
python run.py --url "<GEBCO_URL>"
```

### Custom Configuration
```bash
# High-resolution tiles with fine contours
python run.py \
    --url "<GEBCO_URL>" \
    --tilesize 1024 \
    --precision 32 \
    --interval 50
```

### Individual Stages
```bash
# Run only data download
bathy-pipeline download --output-dir ./my_data

# Run only tile generation
bathy-pipeline tiles \
    --input-file ./my_data/GEBCO_2025.nc \
    --output-dir ./my_tiles

# Run only contour generation
bathy-pipeline contours \
    --input-file ./my_data/GEBCO_2025.nc \
    --output-dir ./my_contours
```

---

## 🛠️ Development

```bash
# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Use Makefile for common tasks
make install    # Install package
make test      # Run tests
make clean     # Clean generated files
make pipeline  # Run full pipeline
```

---

## 📊 Performance Notes

- **Processing time**: ~30-60 minutes for global GEBCO dataset
- **Memory usage**: ~4-8 GB RAM recommended
- **Storage**: ~10-20 GB for complete output
- **Parallel processing**: Automatically uses available CPU cores

---

## 🤝 Contributing

Contributions welcome! Please check the issues tab for current development needs.

---

## 📄 License

MIT License - see LICENSE file for details.