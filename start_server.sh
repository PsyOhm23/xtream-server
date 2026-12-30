#!/bin/bash
cd "$(dirname "$0")"
python3 render_demo_art.py
exec python3 server.py
