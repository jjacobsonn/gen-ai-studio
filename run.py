# filepath: /home/jj/Git/ai-paint/run.py
import os
import sys

# Set the PYTHONPATH
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

print(f"🛠️ Debug: sys.path includes {sys.path}")

try:
    from backend.app.main import app
except ModuleNotFoundError as e:
    print(f"🛠️ Debug: ModuleNotFoundError: {e}")
    raise

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)