#!/bin/bash
# Startup script for elkhedr Local API Server
MODEL_PATH="$HOME/Downloads/ELKHEDR_WORKSPACE/core-engine/BitNet/models/BitNet-b1.58-2B-4T/ggml-model-i2_s.gguf"
SERVER_BIN="$HOME/Downloads/ELKHEDR_WORKSPACE/core-engine/BitNet/build/bin/llama-server"

echo "🚀 Starting elkhedr Local API Server..."
echo "📍 Endpoint: http://localhost:8080/v1"
echo "🛠️ Press Ctrl+C to stop."

"$SERVER_BIN" -m "$MODEL_PATH" --host 0.0.0.0 --port 8080 -t 4 -c 4096
