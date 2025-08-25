#!/bin/bash
echo "Removing application..."

# Stop and remove containers, networks, volumes, images
docker compose down --volumes --rmi all

echo "All application resources removed."
