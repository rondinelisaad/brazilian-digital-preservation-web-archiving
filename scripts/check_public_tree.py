"""Validate the public software tree against its release manifest."""

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN = {
    "data",
    "audit",
    "results",
    "evidence",
    ".venv",
    ".venv312",
    "__pycache__",
}

manifest = ROOT / "MANIFEST.sha256"

expected = {}

for line in manifest.read_text(encoding="utf-8").splitlines():

    match = re.fullmatch(r"([a-f0-9]{64})  (.+)", line)

    if not match:
        raise RuntimeError("Invalid manifest entry")

    digest, name = match.groups()

    name = name.removeprefix("./")
    path = Path(name)

    if (
        path.is_absolute()
        or ".." in path.parts
        or name in expected
        or name == "MANIFEST.sha256"
        or not path.parts
        or path.parts[0] in FORBIDDEN
    ):
        raise RuntimeError(f"Invalid manifest path: {name}")

    expected[name] = digest

actual = set()

for path in ROOT.rglob("*"):

    relative = path.relative_to(ROOT)

    if relative.parts[0] == ".git":
        continue

    if path.is_symlink():
        raise RuntimeError(f"Unexpected symlink: {relative}")

    if any(part in FORBIDDEN for part in relative.parts):
        raise RuntimeError(f"Forbidden component: {relative}")

    if path.is_file():

        name = relative.as_posix()

        if name != "MANIFEST.sha256":
            actual.add(name)

missing = set(expected) - actual
unexpected = actual - set(expected)

if missing or unexpected:
    raise RuntimeError(
        f"Missing: {sorted(missing)}; "
        f"Unexpected: {sorted(unexpected)}"
    )

for name, digest in expected.items():

    actual_digest = hashlib.sha256(
        (ROOT / name).read_bytes()
    ).hexdigest()

    if actual_digest != digest:
        raise RuntimeError(f"Checksum mismatch: {name}")

print(f"PUBLIC_TREE_FILES={len(actual)}")
print("PUBLIC_TREE=PASSED")
