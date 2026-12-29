"""Unpack every data/archives/*.tar.* file into data/ingest.

Usage: uv run bin/unpack_archives.py

Files that already exist in data/ingest are overwritten.
"""

import sys
import tarfile
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
ARCHIVES_DIR = DATA_DIR / "archives"
INGEST_DIR = DATA_DIR / "ingest"


def unpack_all(archives_dir: Path, ingest_dir: Path) -> int:
    """Unpack all archives and return a process exit code."""
    archives = sorted(archives_dir.glob("*.tar.*"))
    if not archives:
        print(f"No *.tar.* files found in {archives_dir}", file=sys.stderr)
        return 1

    ingest_dir.mkdir(parents=True, exist_ok=True)

    failed = 0
    for archive in archives:
        print(f"Unpacking {archive.name} ...", flush=True)
        try:
            with tarfile.open(archive) as tar:
                # The "data" filter rejects members that would land outside ingest_dir.
                tar.extractall(ingest_dir, filter="data")
        except (tarfile.TarError, OSError, EOFError) as exc:
            print(f"Failed to unpack {archive.name}: {exc}", file=sys.stderr)
            failed += 1

    print(
        f"Unpacked {len(archives) - failed} of {len(archives)} archives into {ingest_dir}"
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(unpack_all(ARCHIVES_DIR, INGEST_DIR))
