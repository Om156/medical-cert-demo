from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

APP_NAME = "Medical Certificate Demo"
DEMO_SIGNATURE = str(BASE_DIR / "static/images/signature-demo.png")
