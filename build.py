
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"

def build_project():
    DIST.mkdir(exist_ok=True)

    shutil.copy2(ROOT / "app.py", DIST / "app.py")
    shutil.copy2(ROOT / "README.md", DIST / "README.md")

    print("Construcción del proyecto realizada correctamente.")
    print(f"Archivos generados en: {DIST}")

if __name__ == "__main__":
    build_project()
