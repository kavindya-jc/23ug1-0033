#!/bin/bash
echo "Stopping application..."

# Stop services but keep volumes (persistent data)
docker compose stop

echo "Application stopped. Data is preserved."
