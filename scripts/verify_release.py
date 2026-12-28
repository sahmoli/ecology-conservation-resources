"""Verify release checksums against the raw bytes of a checkout or local ZIP."""
from hashlib import sha256
import argparse
import json
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile


def verify(read_bytes):
    manifest = json.loads(read_bytes("data/release.json"))
    if manifest["checksum_algorithm"] != "sha256":
        raise ValueError("unsupported release checksum algorithm")
    digests = manifest["sha256"]
    if not digests:
        raise ValueError("release inventory is empty")
    for path, expected in digests.items():
        candidate = PurePosixPath(path)
        if candidate.is_absolute() or ".." in candidate.parts or "\\" in path:
            raise ValueError(f"unsafe manifest path: {path}")
        if not re.fullmatch(r"[0-9a-f]{64}", expected):
            raise ValueError(f"invalid SHA-256 in manifest: {path}")
        actual = sha256(read_bytes(path)).hexdigest()
        if actual != expected:
            raise ValueError(f"raw bytes differ: {path}")
    return len(digests)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    if args.candidate.is_dir():
        count = verify(lambda path: (args.candidate / path).read_bytes())
    else:
        with ZipFile(args.candidate) as archive:
            roots = [
                name[:-len("data/release.json")] for name in archive.namelist()
                if name == "data/release.json" or name.endswith("/data/release.json")
            ]
            if len(roots) != 1:
                raise ValueError("expected one release manifest in the archive")
            count = verify(lambda path: archive.read(roots[0] + path))
    print(f"Verified {count} exact-byte SHA-256 digests")


if __name__ == "__main__":
    main()
