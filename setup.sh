#!/bin/bash
echo "============================================"
echo "  FanPulse AI -- Setup Script"
echo "  Hackathon Edition"
echo "============================================"
echo

echo "[1/5] Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "[2/5] Installing dependencies..."
pip install -r requirements.txt

echo "[3/5] Creating .env file..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo ".env file created! Add your API keys."
fi

echo "[4/5] Running migrations..."
python manage.py makemigrations accounts teams players matches insights predictions fantasy social
python manage.py migrate

echo "[5/5] Seeding demo data..."
python seed_data.py

echo
echo "============================================"
echo "  Setup Complete!"
echo "============================================"
echo
echo "Admin Panel  : http://127.0.0.1:8000/admin/"
echo "             : admin / admin123"
echo
echo "Live Demo    : http://127.0.0.1:8000/match/14/live/"
echo
echo "Starting server..."
python manage.py runserver
