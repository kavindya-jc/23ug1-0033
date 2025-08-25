#!/bin/bash
echo "Starting application..."

# Start services in background
docker compose up -d

# Show status
docker compose ps

echo "The web app is available at http://localhost:5000"
