#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Run only the self-contained public examples; no packages, models or network."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def main() -> None:
    if sys.version_info < (3, 11):
        raise SystemExit("Python 3.11+ is required")
    for tool in ("java", "javac"):
        if shutil.which(tool) is None:
            raise SystemExit("A JDK 21+ with java and javac on PATH is required")
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="showcase-sample-checks-") as directory:
        subprocess.run(["javac", "--release", "21", "-Xlint:all", "-Werror", "-d", directory,
                        *map(str, sorted((ROOT / "java").glob("*.java")))], check=True)
        for suite in ("UploadContractTest", "JobProgressTest"):
            subprocess.run(["java", "-cp", directory, "showcase." + suite], check=True)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "discover",
                    "-s", str(ROOT / "python"), "-p", "test_*.py", "-v"],
                   check=True, env=environment)
    print("Public sample checks passed; no private application tests or AI inference ran.")


if __name__ == "__main__":
    main()
