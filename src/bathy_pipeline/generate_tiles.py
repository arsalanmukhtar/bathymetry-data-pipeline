import click
import subprocess
import os
import tempfile
from pathlib import Path
from PIL import Image

@click.command()
@click.argument("input_raster", type=click.Path(exists=True))
@click.argument("output_dir", type=click.Path())
@click.option("--tilesize", default=512, type=int, help="Tile size (256, 512, 1024)")
@click.option(
    "--format",
    default="PNG",
    type=click.Choice(["PNG", "JPG", "WEBP"], case_sensitive=False),
    help="Output image format for tiles",
)
@click.option(
    "--precision", default=32, type=click.Choice([32, 16, 12]), help="Bit precision"
)
def generate_tiles(input_raster, output_dir, tilesize, format, precision):
    """Generate raster XYZ tiles from GEBCO dataset, auto-converting format."""
    
    os.makedirs(output_dir, exist_ok=True)
    format = format.upper()
    
    # Step 1: Handle 32-bit input
    tmp_raster = tempfile.NamedTemporaryFile(suffix=".tif", delete=False).name
    click.echo("⚙️  Preparing raster for tiling...")

    if int(precision) == 32 or format in ["JPG", "WEBP"]:
        # Convert to 8-bit first
        cmd = ["gdal_translate", "-ot", "Byte", "-scale", input_raster, tmp_raster]
        # If JPG/WebP requested, expand to RGB
        if format in ["JPG", "WEBP"]:
            tmp_rgb = tempfile.NamedTemporaryFile(suffix=".tif", delete=False).name
            cmd += ["-b", "1", "-expand", "rgb", tmp_rgb]
            tmp_raster = tmp_rgb

        subprocess.run(cmd, check=True)
        input_for_tiles = tmp_raster
    else:
        input_for_tiles = input_raster

    # Step 2: Run gdal2tiles.py
    cmd_tiles = [
        "gdal2tiles.py",
        "--tilesize", str(tilesize),
        "--resampling", "bilinear",
        "--xyz",
        input_for_tiles,
        output_dir
    ]
    click.echo(f"🚀 Running gdal2tiles.py...")
    subprocess.run(cmd_tiles, check=True)
    click.echo(f"✅ Tiles generated in {output_dir}")

    # Step 3: Convert PNG tiles to JPG/WebP if needed
    if format in ["JPG", "WEBP"]:
        click.echo(f"🔄 Converting tiles to {format}...")
        for png_file in Path(output_dir).rglob("*.png"):
            img = Image.open(png_file)
            out_file = png_file.with_suffix(f".{format.lower()}")
            img.save(out_file, quality=90)
            png_file.unlink()  # remove original PNG
        click.echo(f"✅ Tiles converted to {format}")

    # Clean up temporary files
    if os.path.exists(tmp_raster):
        os.remove(tmp_raster)