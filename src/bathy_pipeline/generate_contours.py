import click
from osgeo import gdal, ogr, osr


@click.command()
@click.argument("input_raster", type=click.Path(exists=True))
@click.argument("output_file", type=click.Path())
@click.option("--interval", default=200, type=int, help="Contour interval in meters")
def generate_contours(input_raster, output_file, interval):
    """Generate contour isolines from raster using GDAL."""
    src_ds = gdal.Open(input_raster)
    band = src_ds.GetRasterBand(1)

    # Spatial reference
    srs = osr.SpatialReference()
    srs.ImportFromWkt(src_ds.GetProjectionRef())

    # Driver selection
    if output_file.endswith(".fgb"):
        drv = ogr.GetDriverByName("FlatGeobuf")
    elif output_file.endswith(".geojsons"):
        drv = ogr.GetDriverByName("GeoJSONSeq")
    else:
        raise click.ClickException("Unsupported output format. Use .fgb or .geojsons")

    dst_ds = drv.CreateDataSource(output_file)
    layer = dst_ds.CreateLayer("contours", srs, ogr.wkbLineString)
    field = ogr.FieldDefn("interval", ogr.OFTInteger)
    layer.CreateField(field)

    gdal.ContourGenerate(band, interval, 0, [], 0, 0, layer, 0, 0)
    dst_ds = None

    click.echo(f"✅ Contours written to {output_file}")