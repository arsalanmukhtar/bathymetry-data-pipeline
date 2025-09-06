.PHONY: install test clean download tiles contours

# Install the package in development mode
install:
	pip install -e ".[dev]"

# Run tests
test:
	pytest tests/ -v

# Clean generated files
clean:
	rm -rf data/* tiles/* contours/*
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -name "*.pyc" -delete

# Pipeline commands
download:
	bathy-pipeline download

tiles:
	bathy-pipeline tiles --input-file data/gebco_data.nc

contours:
	bathy-pipeline contours --input-file data/gebco_data.nc

# Run full pipeline
pipeline: download tiles contours