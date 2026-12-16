"""Optional Freefall dry-run adapter. No installation or network access on import."""
import json
import subprocess
import sys
from pathlib import Path

REVISION = "df37774d3d7c7da9dc87eb2af8f74bdb2ba6e594"
SOURCE = "https://github.com/walidboulanouar/freefall.git"

def plan(executable: Path, text: str, *, timeout: int = 60) -> subprocess.CompletedProcess:
    if not isinstance(text, str) or not text.strip() or len(text) > 2000 or "\x00" in text:
        raise ValueError("A nonempty task of at most 2000 characters is required")
    if type(timeout) is not int or not 1 <= timeout <= 120:
        raise ValueError("Timeout must be an integer between 1 and 120 seconds")
    path = executable.expanduser().resolve(strict=True)
    if not path.is_file():
        raise ValueError("Expected the installed Freefall executable")
    return subprocess.run(
        [str(path), "run", "--dry-run", "--provider", "fake:demo",
         "--decider", "local", "--text", text],
        shell=False, check=True, capture_output=True, text=True, timeout=timeout,
    )

def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python freefall_adapter.py /path/to/freefall 'task'")
    result = plan(Path(sys.argv[1]), sys.argv[2])
    print(json.dumps({"mode": "dry-run", "provider": "fake:demo",
                      "stdout": result.stdout}, ensure_ascii=False))

if __name__ == "__main__":
    main()
