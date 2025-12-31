#!/bin/bash
echo "Testing app container..."
curl -f http://localhost:5000/ || { echo "App is not responding"; exit 1; }
echo "App is Responding Correctly!"
