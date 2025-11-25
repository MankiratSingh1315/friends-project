#!/bin/bash

# Irrigation Monitoring System - Quick Start Script
# This script helps you get started quickly with the irrigation monitoring system

echo "🌱 Irrigation Monitoring System - Quick Start"
echo "=============================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if MQTT broker is running
if command -v mosquitto &> /dev/null; then
    echo "✅ Mosquitto is installed"
    
    # Check if mosquitto is running
    if pgrep -x "mosquitto" > /dev/null; then
        echo "✅ Mosquitto is running"
    else
        echo "⚠️  Mosquitto is not running. Starting it..."
        if command -v systemctl &> /dev/null; then
            sudo systemctl start mosquitto
        else
            mosquitto -d
        fi
    fi
else
    echo "❌ Mosquitto is not installed."
    echo "   Install it with: sudo apt-get install mosquitto (Ubuntu/Debian)"
    echo "   or: brew install mosquitto (macOS)"
    exit 1
fi

# Install Python dependencies
echo ""
echo "📦 Installing Python dependencies..."
pip install fastapi uvicorn paho-mqtt python-multipart

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "📝 Creating .env file..."
    cat > .env << EOF
# Irrigation Monitoring System Configuration
API_V1_STR=/api/v1
MQTT_BROKER=localhost
MQTT_PORT=1883
MQTT_TOPIC=irrigation/data
EOF
    echo "✅ .env file created"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 To start the system:"
echo ""
echo "1. Start the backend server:"
echo "   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "2. Open the dashboard in your browser:"
echo "   http://localhost:8000/static/irrigation_dashboard.html"
echo ""
echo "3. (Optional) Run the simulator to test:"
echo "   python simulate_irrigation_data.py"
echo ""
echo "📚 For more information, see README_IRRIGATION.md"
