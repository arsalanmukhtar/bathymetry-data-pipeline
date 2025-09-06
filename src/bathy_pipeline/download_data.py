import os
import requests
import zipfile
import click

# URL for GEBCO 2025 ice surface elevation ZIP
GEBCO_URL = "https://dap.ceda.ac.uk/bodc/gebco/global/gebco_2025/ice_surface_elevation/netcdf/gebco_2025.zip?download=1"


@click.command()
@click.option(
    "--output", type=click.Path(), required=True, help="Output directory for GEBCO data"
)
def download_data(output):
    """Download GEBCO bathymetry dataset (ZIP) and extract NetCDF locally."""
    os.makedirs(output, exist_ok=True)

    # ZIP file path
    zip_filename = "gebco_2025.zip"
    zip_filepath = os.path.join(output, zip_filename)

    # Check if ZIP already exists
    if not os.path.exists(zip_filepath):
        click.echo(f"⬇️ Downloading GEBCO dataset from {GEBCO_URL}...")
        with requests.get(GEBCO_URL, stream=True) as r:
            r.raise_for_status()
            with open(zip_filepath, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
        click.echo(f"✅ Download complete: {zip_filepath}")
    else:
        click.echo(f"✅ ZIP already exists: {zip_filepath}")

    # Extract ZIP contents
    click.echo(f"📦 Extracting {zip_filepath} to {output} ...")
    with zipfile.ZipFile(zip_filepath, "r") as zip_ref:
        zip_ref.extractall(output)
    click.echo(f"✅ Extraction complete")

    # Optionally remove ZIP after extraction
    os.remove(zip_filepath)
    click.echo(f"🗑️ Removed ZIP file: {zip_filepath}")