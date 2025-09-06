./setup.sh

cd /mnt/e/Suar/pipeline_project
source .venv/bin/activate

bathy-pipeline download-data --output ./data
bathy-pipeline generate-tiles ./data/GEBCO_2025.nc ./tiles --tilesize 512 --precision 32 --format JPG
bathy-pipeline generate-contours ./data/GEBCO_2025.nc ./contours/GEBCO_2025.fgb --interval 200
bathy-pipeline generate-contours ./data/GEBCO_2025.nc ./contours/GEBCO_2025.geojsons --interval 200

