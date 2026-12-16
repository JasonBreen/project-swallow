"""Check the Git index for private Project Swallow inputs, without LFS or a network."""

import os
import re
import subprocess
import sys
from pathlib import PurePosixPath

DISC_METADATA = {"discs/README.md", "discs/manifest.json", "discs/supplementary-manifest.json"}
LOCAL_FOLDERS = {
    "private", "source-discs", "asset-dumps", "generated", "captures",
    "recordings", "local-reports", "memory-dumps", "savestates",
}
PRIVATE_SUFFIXES = (
    ".7z", ".bz2", ".gz", ".xz", ".zip", ".rar", ".tar", ".tgz", ".zst",
    ".bin", ".iso", ".img", ".chd", ".cue", ".ccd", ".sub", ".pbp", ".cso",
    ".m3u", ".xa", ".str", ".tim", ".vag", ".bpb", ".bph", ".spb", ".sph",
    ".exe", ".wav", ".flac", ".mp4", ".mkv", ".avi", ".sav", ".state", ".mcd",
)


def private_path(name: str) -> bool:
    path = PurePosixPath(name.replace("\\", "/").casefold())
    if path.parts[0] == "discs":
        return name not in DISC_METADATA
    return (
        bool(LOCAL_FOLDERS.intersection(path.parts[:-1]))
        or path.name.endswith(PRIVATE_SUFFIXES)
        or bool(re.search(r"\.(7z|zip|rar)\.\d+$", path.name))
        or path.name.startswith(("slps_", "slus_"))
        or path.name in {"system.cnf", ".lfsconfig"}
    )


def git(*args: str, data: bytes = b"") -> bytes:
    return subprocess.check_output(["git", *args], input=data)


def check_index() -> list[str]:
    """Examine indexed objects even if the working copy is missing or smudged."""
    problems = []
    paths = {}
    for entry in git("ls-files", "--stage", "-z", "--full-name").split(b"\0"):
        if not entry:
            continue
        meta, raw = entry.split(b"\t", 1)
        mode, oid, stage = meta.split()
        name = os.fsdecode(raw)
        if stage != b"0":
            problems.append(f"Unmerged index entry {name!r}")
        elif private_path(name):
            problems.append(f"Private file path {name!r}")
        elif mode != b"160000":  # A submodule points at a commit, not a local blob.
            paths.setdefault(oid, []).append(name)

    # LFS pointers are small text blobs. Read their bytes from Git, never the
    # potentially multi-gigabyte contents of an LFS working tree.
    queries = b"".join(oid + b"\n" for oid in paths)
    sizes = git("cat-file", "--batch-check", data=queries).splitlines()
    small = []
    for oid, row in zip(paths, sizes, strict=True):
        actual, kind, size = row.split()
        if actual != oid or kind != b"blob":
            raise ValueError("Unexpected Git object in index")
        if int(size) <= 1024:
            small.append(oid)
    queries = b"".join(oid + b"\n" for oid in small)
    data = git("cat-file", "--batch", data=queries)
    pos = 0
    for oid in small:
        end = data.index(b"\n", pos)
        actual, kind, size = data[pos:end].split()
        if actual != oid or kind != b"blob":
            raise ValueError("Unexpected Git blob in batch")
        pos = end + 1
        blob = data[pos:pos + int(size)]
        pos += int(size) + 1
        if blob.startswith((b"version https://git-lfs.github.com/spec/",
                            b"version https://hawser.github.com/spec/")):
            problems.extend(f"Git LFS pointer {name!r}" for name in paths[oid])
    return problems


if __name__ == "__main__":
    issues = check_index()
    for issue in issues:
        print(issue, file=sys.stderr)
    if issues:
        sys.exit(1)
    print("Public file check passed.")
