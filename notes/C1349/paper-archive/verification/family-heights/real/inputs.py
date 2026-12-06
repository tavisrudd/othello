"""Copy pinned public Green inputs beside this bundle into local scratch."""

from pathlib import Path
import shutil
import sys

here = Path(__file__).resolve().parent
green = here.parents[1] / "green"
destination = Path(sys.argv[1])
for name in [
    "chen.py",
    "cusp.py",
    "diagonal.py",
    "infinity.py",
    "periods.py",
    "mixed.py",
    "requirements.txt",
]:
    shutil.copyfile(green / name, destination / name)
for name in ["diagonal.txt", "mixed.txt"]:
    shutil.copyfile(green / "certificates" / name, destination / name)
shutil.copyfile(here.parent / "finite/matrix.json", destination / "matrix.json")
