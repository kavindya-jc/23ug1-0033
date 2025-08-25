#!/bin/bash
echo "Preparing application..."

# Build images and set up resources
docker compose build

echo "Application prepared. You can now run ./start-app.sh"
