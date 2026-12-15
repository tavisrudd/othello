import hashlib
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / "MANIFEST.json").read_text())
    for item in manifest["files"]:
        path = root / item["path"]
        content = path.read_bytes()
        assert len(content) == item["bytes"], item["path"]
        assert hashlib.sha256(content).hexdigest() == item["sha256"], item["path"]
    print(f'Verified {len(manifest["files"])} files.')


if __name__ == "__main__":
    main()
