#!/bin/bash
# setup.sh: Setup bathymetry pipeline environment
# Ubuntu + WSL, installs all dependencies including Pillow and GDAL

echo "🔹 Starting setup of bathymetry pipeline..."

# 1️⃣ Update Ubuntu packages
echo "🔄 Updating Ubuntu packages..."
sudo apt update && sudo apt upgrade -y

# 2️⃣ Install system dependencies
echo "📦 Installing system dependencies (Python, GDAL, unzip, curl)..."
sudo apt install -y python3 python3-pip python3-venv gdal-bin libgdal-dev zip unzip curl

# 3️⃣ Create Python virtual environment
echo "🌱 Creating Python virtual environment (.venv)..."
python3 -m venv .venv

# 4️⃣ Activate virtual environment
echo "⚡ Activating virtual environment..."
source .venv/bin/activate

# 5️⃣ Upgrade pip
echo "🔼 Upgrading pip..."
pip install --upgrade pip

# 6️⃣ Install Python packages
echo "📥 Installing Python packages: click, requests, numpy, pillow..."
pip install --upgrade setuptools wheel
pip install click requests numpy pillow

# 7️⃣ Install GDAL Python bindings matching system GDAL version
GDAL_VERSION=$(gdal-config --version)
echo "🛠 Installing GDAL Python bindings for version $GDAL_VERSION..."
pip install "pygdal==$GDAL_VERSION.*"

# 8️⃣ Confirm installation
echo "✅ Setup complete!"
echo "💡 Activate the environment with:"
echo "    source .venv/bin/activate"
echo "💡 Then test the CLI with:"
echo "    bathy-pipeline --help"

echo "🔹 Bathymetry pipeline environment is ready."
