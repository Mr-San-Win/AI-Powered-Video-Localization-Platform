# SPDX-License-Identifier: MIT
"""Generic document-conversion example, deliberately not the media compatibility schema."""
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import re


def file_digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


@dataclass(frozen=True)
class ConversionSpec:
    source_sha256: str
    converter_version: str
    output_format: str

    def __post_init__(self):
        if not isinstance(self.source_sha256, str) or not re.fullmatch("[0-9a-f]{64}", self.source_sha256):
            raise ValueError("Expected a lowercase SHA-256 digest")
        if not all(isinstance(value, str) and value.strip()
                   for value in (self.converter_version, self.output_format)):
            raise ValueError("Version and output format are required")

    def key(self) -> str:
        # Request IDs, timestamps, local paths and logging fields are not semantic inputs.
        payload = {"schema": 1, "operation": "document_conversion", "inputs": asdict(self)}
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=False, allow_nan=False).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()


@dataclass(frozen=True)
class ArtifactRecord:
    request_key: str
    output_sha256: str

    def reusable(self, spec: ConversionSpec, artifact: Path) -> bool:
        # Caller supplies an already owner-scoped path. This is not an authorization layer.
        if self.request_key != spec.key() or artifact.is_symlink() or not artifact.is_file():
            return False
        try:
            return file_digest(artifact) == self.output_sha256
        except OSError:
            return False
