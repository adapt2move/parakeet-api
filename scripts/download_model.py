"""Fetch the checksum-pinned model files used by the Parakeet worker."""

import hashlib
import tempfile
import urllib.request
from pathlib import Path

BASE_URL = (
    "https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8"
    "/resolve/2bda32ec70b097a55adaa07d9a7173915b43cc78"
)
SHA256 = {
    "decoder.int8.onnx": "179e50c43d1a9de79c8a24149a2f9bac6eb5981823f2a2ed88d655b24248db4e",
    "encoder.int8.onnx": "acfc2b4456377e15d04f0243af540b7fe7c992f8d898d751cf134c3a55fd2247",
    "joiner.int8.onnx": "3164c13fc2821009440d20fcb5fdc78bff28b4db2f8d0f0b329101719c0948b3",
    "tokens.txt": "d58544679ea4bc6ac563d1f545eb7d474bd6cfa467f0a6e2c1dc1c7d37e3c35d",
}


def main(target=Path("/models")):
    target.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target) as directory:
        for name, expected in SHA256.items():
            path = Path(directory) / name
            urllib.request.urlretrieve(f"{BASE_URL}/{name}", path)
            with path.open("rb") as source:
                if hashlib.file_digest(source, "sha256").hexdigest() != expected:
                    raise RuntimeError(f"Model checksum mismatch for {name}")
        for name in SHA256:
            (Path(directory) / name).replace(target / name)


if __name__ == "__main__":
    main()
