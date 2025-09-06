import click
from .download_data import download_data
from .generate_tiles import generate_tiles
from .generate_contours import generate_contours


@click.group()
def cli():
    """Bathymetry Processing Pipeline (GEBCO + GDAL)."""
    pass


cli.add_command(download_data, "download-data")
cli.add_command(generate_tiles, "generate-tiles")
cli.add_command(generate_contours, "generate-contours")