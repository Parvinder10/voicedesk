import sys
import os

# VoiceDesk Vercel Serverless Function entrypoint (v1.0.2)
os.environ.setdefault("VERCEL", "1")

# Ensure backend directory is in sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.join(current_dir, "..", "backend")
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from app.main import app
