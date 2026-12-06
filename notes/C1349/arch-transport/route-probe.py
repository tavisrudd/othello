"""Record the reference interpreter and FLINT binary for optional toolchain replay."""

import hashlib
from importlib import metadata
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import flint


def sha256(path):
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


with tempfile.TemporaryDirectory(prefix=".imports-", dir=Path.cwd()) as source:
    subprocess.run([sys.executable, "-B", "inputs.py", source], check=True)
    sys.path.insert(0, source)
    import periods, chen, infinity, diagonal, mixed

assert flint.__version__ == "0.9.0"
package = metadata.distribution("python-flint")
libraries = [p for p in package.files if p.name.startswith("libflint") and ".so" in p.name]
result = {
    "python_version": sys.version.split()[0],
    "python_flint_version": flint.__version__,
    "flint_version": flint.__FLINT_VERSION__,
    "interpreter_sha256": sha256(Path(sys.executable).resolve()),
    "flint_init_sha256": sha256(Path(flint.__file__)),
    "bundled_flint_libraries": {p.name: sha256(package.locate_file(p)) for p in libraries},
    "modules": ["periods", "chen", "infinity", "diagonal", "mixed"],
}
print(json.dumps(result, indent=2, sort_keys=True))
