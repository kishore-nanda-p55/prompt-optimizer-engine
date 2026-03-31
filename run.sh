#!/usr/bin/env bash
set -e

echo ""
echo " ========================================="
echo "  🪄  Prompt Optimizer Engine"
echo " ========================================="
echo ""

# Check Python 3.10+
if ! command -v python3 &>/dev/null; then
    echo " [ERROR] python3 not found."
    echo " Install Python 3.10+ from https://python.org"
    exit 1
fi

PYVER=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
PYMIN=$(python3 -c "import sys; print(sys.version_info.minor)")
PYMAJ=$(python3 -c "import sys; print(sys.version_info.major)")

if [ "$PYMAJ" -lt 3 ] || { [ "$PYMAJ" -eq 3 ] && [ "$PYMIN" -lt 10 ]; }; then
    echo " [ERROR] Python 3.10+ required. You have $PYVER"
    exit 1
fi

echo " Python detected: $PYVER"

# Install dependencies
echo ""
echo " Installing dependencies..."
pip3 install -r requirements.txt --quiet
echo " Dependencies ready."
echo ""

# API key hint
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo " TIP: Set your API key before launching:"
    echo "      export ANTHROPIC_API_KEY=sk-ant-..."
    echo " Or paste it directly in the app sidebar."
    echo ""
fi

# Launch
echo " Starting the app at http://localhost:8501"
echo " Press Ctrl+C to stop."
echo ""
streamlit run app.py --server.headless false
