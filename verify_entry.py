"""Run the entry twice in fresh directories and check the delivered bytes."""

import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def main() -> None:
    results = []
    entrypoint = Path(__file__).resolve().with_name("main.py")
    for run in (1, 2):
        with tempfile.TemporaryDirectory(prefix="monday-punchline-") as directory:
            output_dir = Path(directory) / "output"
            environment = dict(os.environ, OUTPUT_DIR=str(output_dir))
            subprocess.run([sys.executable, str(entrypoint)], env=environment, check=True)
            assert sorted(path.name for path in output_dir.iterdir()) == ["entry.txt"]
            data = (output_dir / "entry.txt").read_bytes()
            joke = data.decode("utf-8", errors="strict")
            assert 1 <= len(joke) <= 200
            assert joke.strip()
            assert joke.splitlines() == [joke]
            assert not data.endswith((b"\n", b"\r"))
            results.append(data)
            print(f"Run {run}: {len(joke)} characters, {len(data)} bytes")
            print(f"SHA256: {hashlib.sha256(data).hexdigest()}")

    assert results[0] == results[1], "The two runs must produce identical bytes."
    print("PASS: byte-identical UTF-8, one non-blank line, no trailing newline.")
    print(results[0].decode("utf-8"))


if __name__ == "__main__":
    main()
