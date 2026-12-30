"""Exercise the browser downloads and run the Ruff example on Docker."""

import os
import shutil
import subprocess
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import Page, expect, sync_playwright


def download_file(page: Page, dest: Path, preview: str | None = None) -> None:
    with page.expect_download() as pending:
        page.get_by_role("link", name=f"Download {dest.name}", exact=True).click()
    download = pending.value
    assert download.suggested_filename == dest.name, download.suggested_filename
    download.save_as(dest)
    if preview:
        encoding = "utf-8-sig" if dest.suffix == ".ps1" else "utf-8"
        assert dest.read_bytes() == page.locator("#" + preview).inner_text().encode(encoding)


def check_shell(page: Page, folder: Path, shell: str) -> None:
    ps = shell == "ps"
    executable = shutil.which("pwsh" if ps else "bash")
    if not executable:
        raise RuntimeError("The builder check requires PowerShell and Bash.")
    command = [executable, "-NoProfile", "-NonInteractive", "-Command"] if ps else [executable, "-c"]
    page.select_option("#shell", shell)
    download_file(page, folder / ("run.ps1" if ps else "run.sh"), "script")
    sample = page.locator("#ruff-how").inner_text()
    if ps and os.name == "nt":
        sample = page.locator("#unblock-how").inner_text() + "\n" + sample
    result = subprocess.run([*command, sample], cwd=folder, encoding="utf-8", capture_output=True, timeout=240)
    # PowerShell -Command normalizes a failed native exit to 1.
    assert result.returncode == 1 and "F401" in result.stdout, (result.stdout, result.stderr)

    page.get_by_text("Install on PATH", exact=True).click()
    name = page.locator("#installed-how").inner_text()
    download_file(page, folder / name)
    install = page.locator("#install-how").inner_text().splitlines()
    install[0] = "$bin = Join-Path $PWD 'test bin'" if ps else 'bin="$PWD/test bin"'
    setup_path = page.locator("#path-how").inner_text()
    other_dir = "Set-Location .." if ps else "cd .."
    lines = [*install, setup_path, other_dir, name + " --version"]
    if ps:
        lines.insert(0, "$ErrorActionPreference = 'Stop'")
        lines.append("exit $LASTEXITCODE")
    else:
        lines.insert(0, "set -eu")
    result = subprocess.run(
        [*command, "\n".join(lines)], cwd=folder, encoding="utf-8", capture_output=True, timeout=240
    )
    assert result.returncode == 0 and "ruff " in result.stdout, (result.stdout, result.stderr)
    assert (folder / "test bin" / name).is_file()
    page.get_by_text("Install on PATH", exact=True).click()


def main() -> None:
    handler = partial(SimpleHTTPRequestHandler, directory="homepage")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, TemporaryDirectory() as temp:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as playwright:
                channel = os.environ.get("BROWSER_CHANNEL") or ("msedge" if os.name == "nt" else "chrome")
                browser = playwright.chromium.launch(channel=channel)
                page = browser.new_page(viewport={"width": 1280, "height": 800})
                page.goto(f"http://127.0.0.1:{server.server_port}/")
                for width, height in ((390, 844), (1280, 800)):
                    page.set_viewport_size({"width": width, "height": height})
                    package = page.get_by_role("link", name="Safe Whale from PyPI")
                    expect(package).to_have_attribute("href", "https://pypi.org/project/safe-whale/")
                    expect(package).to_be_in_viewport(ratio=1)
                    expect(page.get_by_text("pipx install safe-whale", exact=True)).to_be_in_viewport(ratio=1)
                page.get_by_role("link", name="Build a Dockerfile and launcher").click()
                example = page.get_by_role("heading", name="Try Ruff on a line of Python")
                expect(example).to_be_visible()
                expect(page.locator("#ruff-example pre")).to_be_visible()
                for preview in ("image", "script"):
                    expect(page.locator("#" + preview)).to_be_in_viewport()
                download_file(page, Path(temp) / "Dockerfile", "image")
                for shell in ("bash", "ps"):
                    check_shell(page, Path(temp), shell)
                page.select_option("#tool", "httpie")
                expect(example).to_be_hidden()
                expect(page.locator("#image")).to_contain_text('ENTRYPOINT ["http"]')
                page.set_viewport_size({"width": 320, "height": 700})
                page.get_by_role("navigation", name="Jump to file").get_by_text("run.ps1").click()
                expect(page.get_by_role("heading", name="run.ps1")).to_be_in_viewport()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                browser.close()
        finally:
            server.shutdown()

        print("Bash and PowerShell downloads passed the Ruff example and ran by name from PATH.")


if __name__ == "__main__":
    main()
