#!/bin/bash

echo "=========================================="
echo "BASHIRALIGSM UNLOCK TOOL v1.0.0"
echo "THE MASTER KEY TO YOUR DIGITAL ACCESS"
echo "=========================================="

echo "[1/4] Updating packages..."
pkg update -y

echo "[2/4] Installing Python and tools..."
pkg install -y python android-tools

echo "[3/4] Installing Python packages..."
pip install prettytable

echo "[4/4] Setting permissions..."
chmod +x main.py

echo "=========================================="
echo "✅ INSTALLATION COMPLETE!"
echo "=========================================="
echo "Run: python main.py"
echo "=========================================="
