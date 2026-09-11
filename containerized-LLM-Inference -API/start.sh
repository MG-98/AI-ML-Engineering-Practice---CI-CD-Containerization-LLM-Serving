#!/bin/bash
set -e

echo "Starting Ollama..."

ollama serve &

echo "Waiting for Ollama..."

until curl -s http://localhost:11434/api/tags > /dev/null
do
    sleep 1
done

echo "Ollama ready"

if ! ollama list | grep -q "smollm2:135m"; then
    echo "Downloading model..."
    ollama pull smollm2:135m
fi


echo "Starting Flask..."

gunicorn \
    --bind 0.0.0.0:5000 \
    app:app