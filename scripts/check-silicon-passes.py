import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path


EXPECTED_PASSES = {
    "silicon_bmux_case",
    "silicon_compare",
    "silicon_eq_decoder",
    "silicon_gates",
    "silicon_legalize",
    "silicon_logic",
    "silicon_memory_lower",
    "silicon_memrd_address",
    "silicon_mux",
    "silicon_pmux_bmux",
    "silicon_shift",
    "silicon_validate",
}


def main():
    parser = argparse.ArgumentParser(description="Check the pass registry of packaged Yosys")
    parser.add_argument("archive", type=Path)
    archive = parser.parse_args().archive

    with tempfile.TemporaryDirectory() as directory:
        shutil.unpack_archive(archive, directory)
        name = "yosys.exe" if archive.suffix == ".zip" else "yosys"
        binary = Path(directory) / "bin" / name
        if not binary.is_file():
            raise SystemExit(f"Missing bin/{name} in {archive}")

        # With no arguments, help enumerates the runtime pass registry.
        result = subprocess.run(
            [binary, "-Q", "-T", "-p", "help"],
            cwd=directory,
            stdout=subprocess.PIPE,
            text=True,
            errors="replace",
            check=True,
            timeout=60,
        )
        registered = {
            line.split()[0] for line in result.stdout.splitlines()
            if line.lstrip().startswith("silicon_")
        }
        missing = EXPECTED_PASSES - registered
        if missing:
            raise SystemExit(f"Missing SILICON passes in {archive}: {', '.join(sorted(missing))}")
        print(f"Verified {len(EXPECTED_PASSES)} native SILICON passes in {archive}")


if __name__ == "__main__":
    main()
