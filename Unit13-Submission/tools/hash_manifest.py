import argparse
import hashlib
import re
from pathlib import Path, PurePosixPath


MANIFEST_NAME = "SHA256SUMS"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def files_to_hash(root: Path) -> dict[str, Path]:
    return {
        path.relative_to(root).as_posix(): path
        for path in sorted(root.rglob("*"))
        if path.is_file() and path.name != MANIFEST_NAME
    }


def write_manifest(root: Path) -> int:
    root = root.resolve()
    entries = files_to_hash(root)
    manifest = root / MANIFEST_NAME
    with manifest.open("w", encoding="utf-8", newline="\n") as stream:
        for relative, path in entries.items():
            stream.write(f"{sha256_file(path)}  {relative}\n")
    return len(entries)


def read_manifest(root: Path) -> dict[str, str]:
    manifest = root / MANIFEST_NAME
    expected = {}
    with manifest.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            line = line.rstrip("\r\n")
            if not line:
                continue
            match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
            if match is None:
                raise ValueError(f"Invalid manifest line {line_number}")
            digest, relative = match.groups()
            entry_path = PurePosixPath(relative)
            if entry_path.is_absolute() or ".." in entry_path.parts or "\\" in relative:
                raise ValueError(f"Unsafe manifest path on line {line_number}")
            if relative in expected:
                raise ValueError(f"Duplicate manifest path on line {line_number}")
            expected[relative] = digest
    return expected


def verify_manifest(root: Path) -> int:
    root = root.resolve()
    expected = read_manifest(root)
    actual = files_to_hash(root)
    if set(expected) != set(actual):
        missing = sorted(set(expected) - set(actual))
        unlisted = sorted(set(actual) - set(expected))
        raise ValueError(f"Manifest file set mismatch; missing={missing}, unlisted={unlisted}")

    mismatched = [
        relative
        for relative, path in actual.items()
        if sha256_file(path) != expected[relative]
    ]
    if mismatched:
        raise ValueError("SHA-256 mismatch: " + ", ".join(mismatched))
    return len(expected)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("evidence-packet"))
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--verify", action="store_true")
    args = parser.parse_args()

    if args.write:
        count = write_manifest(args.root)
        print(f"WROTE: {count} evidence file(s) hashed in {args.root / MANIFEST_NAME}")
    else:
        count = verify_manifest(args.root)
        print(f"PASS: {count} evidence file(s) match {args.root / MANIFEST_NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
