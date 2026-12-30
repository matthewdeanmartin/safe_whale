"""Build the distribution and exercise its installed commands outside the checkout."""

import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def main() -> None:
    with TemporaryDirectory(prefix="safe-whale-wheel-") as temp:
        root = Path(temp)
        subprocess.run(["uv", "build", "--no-sources", "--out-dir", temp], check=True)
        (wheel,) = root.glob("*.whl")
        venv = root / "venv"
        subprocess.run(["uv", "venv", "--python", sys.executable, str(venv)], check=True)
        bin_dir = venv / ("Scripts" if os.name == "nt" else "bin")
        python = bin_dir / ("python.exe" if os.name == "nt" else "python")
        subprocess.run(
            ["uv", "pip", "install", "--no-index", "--python", str(python), str(wheel)], cwd=root, check=True
        )
        # Check the artifact's declared requirements even if uv has a dependency cached.
        probe = (
            "from importlib.metadata import distribution; "
            "d = distribution('safe-whale'); assert not d.requires, d.requires; print(d.version)"
        )
        version = subprocess.check_output([python, "-I", "-X", "utf8", "-c", probe], cwd=root, encoding="utf-8").strip()
        env = {**os.environ, "PYTHONPATH": "", "SAFE_WHALE_DATA_DIR": str(root / "data")}
        for name in ("safe-whale", "safe_whale"):
            cli = bin_dir / (name + ".exe" if os.name == "nt" else name)
            actual = subprocess.check_output([cli, "--version"], cwd=root, env=env, encoding="utf-8").strip()
            assert actual == f"safe-whale {version}", actual
            subprocess.run(
                [cli, "run", "--dry-run", "--engine", "docker", "ruff", "--", "--version"],
                cwd=root,
                env=env,
                check=True,
                stdout=subprocess.DEVNULL,
            )
        print(f"Both CLI launchers passed from an isolated install of {wheel.name}.")


if __name__ == "__main__":
    main()
