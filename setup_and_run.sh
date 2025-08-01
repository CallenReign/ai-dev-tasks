#!/bin/bash

echo "🚀 Setting up Anime Waifu Generator..."

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "📦 Installing required dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
    echo "🎨 Generating your anime waifu..."
    python3 generate_anime_waifu.py
else
    echo "❌ Failed to install dependencies. Please check the error messages above."
    exit 1
fi