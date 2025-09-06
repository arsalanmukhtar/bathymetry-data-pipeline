#!/usr/bin/env python3
import os
import sys
import subprocess
import click
import zipfile
import shutil


# -----------------------------
# Utility functions
# -----------------------------
def run_command(cmd):
    """Run shell command and print output."""
    print(f"🚀 Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, shell=False)
    if result.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}")


def clip_raster_to_bounds(input_raster, output_raster):
    """Clip raster to valid geographic bounds (-180,180 / -90,90)."""
    print("🌍 Clipping raster to valid geographic bounds...")
    cmd = [
        "gdalwarp",
        "-t_srs",
        "EPSG:4326",
        "-te",
        "-180",
        "-90",
        "180",
        "90",
        input_raster,
        output_raster,
    ]
    run_command(cmd)


def extract_zip(zip_path, extract_dir):
    """Extract a zip file and return the first raster file inside."""
    print(f"📦 Extracting {zip_path} ...")
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(extract_dir)
    # Find first .nc, .tif, .tiff inside extracted folder
    for root, dirs, files in os.walk(extract_dir):
        for f in files:
            if f.lower().endswith((".nc", ".tif", ".tiff")):
                raster_path = os.path.join(root, f)
                print(f"✅ Found raster: {raster_path}")
                return raster_path
    raise RuntimeError("No raster file found in ZIP!")


# -----------------------------
# CLI
# -----------------------------
@click.command()
@click.option("--url", required=True, help="GEBCO download URL (NetCDF/GeoTIFF/ZIP)")
@click.option("--data-dir", default="./data", help="Folder to store downloaded data")
@click.option("--tiles-dir", default="./tiles", help="Folder to store raster tiles")
@click.option(
    "--contours-dir", default="./contours", help="Folder to store contour files"
)
@click.option("--tilesize", default=512, help="Tile size (256, 512, 1024)")
@click.option(
    "--precision", default=32, type=int, help="Tile bit precision (32, 16, 12)"
)
@click.option(
    "--tileformat",
    default="PNG",
    type=click.Choice(["PNG", "JPG", "WEBP"]),
    help="Tile image format",
)
@click.option("--interval", default=200, help="Contour interval in meters")
def main(
    url, data_dir, tiles_dir, contours_dir, tilesize, precision, tileformat, interval
):
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(tiles_dir, exist_ok=True)
    os.makedirs(contours_dir, exist_ok=True)

    # -----------------------------
    # Step 1: Download
    # -----------------------------
    print(f"⬇️ Downloading GEBCO dataset from {url} ...")
    filename = os.path.basename(url.split("?")[0])  # remove query params
    filepath = os.path.join(data_dir, filename)
    if not os.path.exists(filepath):
        run_command(["curl", "-L", url, "-o", filepath])
    else:
        print(f"✅ File already exists: {filepath}")

    # -----------------------------
    # Step 1b: Extract if ZIP
    # -----------------------------
    if filepath.lower().endswith(".zip"):
        raster_file = extract_zip(filepath, data_dir)
    else:
        raster_file = filepath

    # -----------------------------
    # Step 2: Generate Tiles
    # -----------------------------
    print("⚙️ Preparing raster for tiling...")
    vrt_path = os.path.join(
        "/tmp", f"{os.path.splitext(os.path.basename(raster_file))[0]}_scaled.vrt"
    )
    run_command(
        ["gdal_translate", "-of", "VRT", "-ot", "Byte", "-scale", raster_file, vrt_path]
    )
    print("🖼 Generating raster tiles...")
    run_command(
        [
            "gdal2tiles.py",
            "--tilesize",
            str(tilesize),
            "--resampling",
            "bilinear",
            "--xyz",
            vrt_path,
            tiles_dir,
        ]
    )
    print(f"✅ Tiles written to {tiles_dir}")

    # -----------------------------
    # Step 3: Clip raster for contours
    # -----------------------------
    clipped_raster = os.path.join(
        "/tmp", f"{os.path.splitext(os.path.basename(raster_file))[0]}_clipped.tif"
    )
    clip_raster_to_bounds(raster_file, clipped_raster)

    # -----------------------------
    # Step 4: Generate Contours
    # -----------------------------
    base_name = os.path.splitext(os.path.basename(raster_file))[0]
    fgb_output = os.path.join(contours_dir, f"{base_name}.fgb")
    geojsons_output = os.path.join(contours_dir, f"{base_name}.geojsons")

    print("⚡ Generating FlatGeobuf contours...")
    run_command(
        [
            "bathy-pipeline",
            "generate-contours",
            clipped_raster,
            fgb_output,
            "--interval",
            str(interval),
        ]
    )

    print("⚡ Generating GeoJSONSeq contours...")
    run_command(
        [
            "bathy-pipeline",
            "generate-contours",
            clipped_raster,
            geojsons_output,
            "--interval",
            str(interval),
        ]
    )

    print("🎉 All steps completed successfully!")


if __name__ == "__main__":
    main()
