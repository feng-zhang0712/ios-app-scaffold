#!/usr/bin/env python3
"""
Create a new iOS application from the bundled template (UIKit + XcodeGen + local SPM: DesignSystem, CoreKit).
"""

from __future__ import annotations

import argparse
import datetime as dt
import plistlib
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, Iterable, List

SCAFFOLD_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = SCAFFOLD_ROOT / "template"
DEFAULT_OUTPUT_DIR = Path("/Users/frank/Desktop/Workspace")
FILE_HEADER_MODES = ("none", "minimal")

TEXT_SUFFIXES = {
    ".swift",
    ".md",
    ".yml",
    ".yaml",
    ".json",
    ".plist",
    ".xcconfig",
    ".sh",
    ".py",
    ".toml",
}
TEXT_FILENAMES = {
    ".gitignore",
    ".swiftlint.yml",
    ".gitattributes",
    "Podfile",
    "Makefile",
    "Package.swift",
    "project.yml",
}


def is_probably_text(path: Path) -> bool:
    if path.name in TEXT_FILENAMES:
        return True
    return path.suffix.lower() in TEXT_SUFFIXES


def replace_in_file(path: Path, mapping: Dict[str, str]) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return
    original = text
    for key, value in mapping.items():
        text = text.replace(key, value)
    if text != original:
        # Avoid pathlib's `newline=` (requires Python 3.10+); normalize to \n for consistency.
        path.write_text(text.replace("\r\n", "\n"), encoding="utf-8")


def copy_template(template: Path, dest: Path) -> None:
    def ignore(_dir: str, names: List[str]) -> List[str]:
        return [n for n in names if n in {".DS_Store", ".git"}]

    shutil.copytree(template, dest, dirs_exist_ok=False, ignore=ignore)


def rename_placeholder_paths(root: Path, product_name: str) -> None:
    paths: List[Path] = [p for p in root.rglob("*") if "__PRODUCT_NAME__" in p.name]
    for path in sorted(paths, key=lambda p: len(p.parts), reverse=True):
        new_name = path.name.replace("__PRODUCT_NAME__", product_name)
        new_path = path.with_name(new_name)
        if new_path != path:
            path.rename(new_path)


def sanitize_pascal_case(raw: str) -> str:
    raw = raw.strip()
    if not raw:
        raise ValueError("Product name is empty.")
    parts = [p for p in re.split(r"[^A-Za-z0-9]+", raw) if p]
    if not parts:
        raise ValueError("Product name must contain at least one alphanumeric segment.")
    pascal = "".join(p[0].upper() + p[1:] for p in parts)
    if not pascal[0].isalpha():
        raise ValueError("Product name must start with a letter after normalization.")
    return pascal


def validate_bundle_id(bundle_id: str) -> None:
    # Reverse-DNS: at least two segments; allow digits; no leading/trailing dots.
    pattern = r"^(?:[a-zA-Z][a-zA-Z0-9-]*\.)+[a-zA-Z][a-zA-Z0-9-]*$"
    if not re.fullmatch(pattern, bundle_id):
        raise ValueError(
            "Invalid bundle identifier. Example: com.company.app (letters, digits, hyphen, dots; "
            "each segment must start with a letter)."
        )


def bundle_id_prefix(bundle_id: str) -> str:
    parts = bundle_id.split(".")
    if len(parts) < 2:
        return bundle_id
    return ".".join(parts[:-1])


def parse_min_ios(value: str) -> tuple[str, int]:
    value = value.strip()
    m = re.fullmatch(r"(\d+)(?:\.(\d+))?", value)
    if not m:
        raise ValueError(f'Invalid iOS version {value!r}. Use e.g. "17" or "17.0".')
    major = int(m.group(1))
    minor = int(m.group(2) or 0)
    if major < 15 or major > 99:
        raise ValueError("iOS major version must be between 15 and 99.")
    return f"{major}.{minor}", major


def which(cmd: str) -> str | None:
    return shutil.which(cmd)


def run(
    argv: List[str],
    *,
    cwd: Path | None = None,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        argv,
        cwd=cwd,
        check=check,
        text=True,
        capture_output=True,
    )


def try_install_xcodegen() -> bool:
    if not shutil.which("brew"):
        print("Homebrew not found; install XcodeGen manually, e.g. `brew install xcodegen`.", file=sys.stderr)
        return False
    print("Installing XcodeGen via Homebrew…")
    result = subprocess.run(["brew", "install", "xcodegen"])
    return result.returncode == 0


def prompt_if_missing(value: str | None, prompt: str) -> str:
    if value and value.strip():
        return value.strip()
    return input(prompt).strip()


def display_name_from_product(product: str) -> str:
    spaced = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", product).strip()
    return spaced or product


def apply_replacements(root: Path, mapping: Dict[str, str]) -> None:
    for path in root.rglob("*"):
        if path.is_file() and is_probably_text(path):
            replace_in_file(path, mapping)


def write_template_macros(xcodeproj_path: Path, file_header_mode: str) -> None:
    shared_data_dir = xcodeproj_path / "xcshareddata"
    shared_data_dir.mkdir(parents=True, exist_ok=True)

    if file_header_mode == "none":
        header = ""
    else:
        header = (
            "// ___FILENAME___\n"
            "// ___PROJECTNAME___\n"
            "//\n"
            "// Created by ___FULLUSERNAME___ on ___DATE___.\n"
            "//\n"
        )

    macros = {
        "FILEHEADER": header,
    }
    with (shared_data_dir / "IDETemplateMacros.plist").open("wb") as file_obj:
        plistlib.dump(macros, file_obj, sort_keys=True)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a new UIKit iOS app (XcodeGen + DesignSystem + CoreKit local packages).",
    )
    parser.add_argument(
        "product",
        nargs="?",
        help="Swift module / target name in PascalCase (e.g. MyBankApp). Prompted if omitted.",
    )
    parser.add_argument(
        "--bundle-id",
        dest="bundle_id",
        default=None,
        help="Application bundle identifier (e.g. com.frank.mybankapp). Prompted if omitted.",
    )
    parser.add_argument(
        "--display-name",
        dest="display_name",
        default=None,
        help="User-visible name on the Home Screen (defaults to spaced PascalCase of product).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"Directory that will contain the new project folder (default: {DEFAULT_OUTPUT_DIR}).",
    )
    parser.add_argument(
        "--project-dir",
        dest="project_dir",
        default=None,
        help="Project folder name (default: same as product name).",
    )
    parser.add_argument(
        "--min-ios",
        dest="min_ios",
        default="17.0",
        help='Minimum iOS version / deployment target (default: "17.0").',
    )
    parser.add_argument(
        "--development-team",
        dest="development_team",
        default="",
        help="Apple Developer Team ID, or leave empty to configure signing in Xcode later.",
    )
    parser.add_argument(
        "--copyright-year",
        dest="copyright_year",
        default=str(dt.date.today().year),
        help="Year used in generated README (default: current year).",
    )
    parser.add_argument(
        "--template",
        type=Path,
        default=None,
        help=f"Override template directory (default: {TEMPLATE_DIR}).",
    )
    parser.add_argument(
        "--no-git",
        action="store_true",
        help="Do not run `git init` (and initial commit) in the new project.",
    )
    parser.add_argument(
        "--open",
        action="store_true",
        help="Open the generated .xcodeproj in Xcode.",
    )
    parser.add_argument(
        "--install-xcodegen",
        action="store_true",
        help="If XcodeGen is missing, attempt `brew install xcodegen` (requires Homebrew).",
    )
    parser.add_argument(
        "--skip-xcodegen",
        action="store_true",
        help="Expand and customize the template only; you run `xcodegen generate` later (offline/air-gapped).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Delete an existing destination folder before scaffolding.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print resolved values and exit without writing files.",
    )
    parser.add_argument(
        "--file-header",
        choices=FILE_HEADER_MODES,
        default="none",
        help="Header style for newly created Swift files in Xcode: none (default) or minimal.",
    )

    if argv is None:
        args = parser.parse_args()
    else:
        args = parser.parse_args(list(argv))

    template = (args.template or TEMPLATE_DIR).resolve()
    if not template.is_dir():
        print(f"Template directory not found: {template}", file=sys.stderr)
        return 1

    product_raw = prompt_if_missing(args.product, "Product / module name (PascalCase, e.g. MyBankApp): ")
    bundle_id = prompt_if_missing(args.bundle_id, "Bundle identifier (e.g. com.frank.mybankapp): ")

    try:
        product = sanitize_pascal_case(product_raw)
        validate_bundle_id(bundle_id)
        min_ios, min_major = parse_min_ios(args.min_ios)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    display_name = (args.display_name or "").strip() or display_name_from_product(product)

    project_folder = (args.project_dir or product).strip()
    if not project_folder:
        print("--project-dir / folder name must not be empty.", file=sys.stderr)
        return 1

    dest = (args.output.expanduser().resolve() / project_folder).resolve()

    mapping: Dict[str, str] = {
        "__PRODUCT_NAME__": product,
        "__BUNDLE_ID__": bundle_id,
        "__BUNDLE_ID_PREFIX__": bundle_id_prefix(bundle_id),
        "__DISPLAY_NAME__": display_name,
        "__MIN_IOS__": min_ios,
        "__MIN_IOS_MAJOR__": str(min_major),
        "__DEVELOPMENT_TEAM__": args.development_team.strip(),
        "__COPYRIGHT_YEAR__": args.copyright_year.strip(),
        "__SCAFFOLD_DATE__": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }

    if args.dry_run:
        print("Dry run — resolved configuration:")
        print(f"  destination: {dest}")
        for key, value in mapping.items():
            print(f"  {key}: {value}")
        return 0

    if dest.exists():
        if args.force:
            shutil.rmtree(dest)
        else:
            print(
                f"Destination already exists: {dest}\n"
                "Re-run with --force to replace it, or choose a different --project-dir / --output.",
                file=sys.stderr,
            )
            return 1

    xcodegen: str | None = None
    if not args.skip_xcodegen:
        xcodegen = which("xcodegen")
        if not xcodegen and args.install_xcodegen:
            if try_install_xcodegen():
                xcodegen = which("xcodegen")
        if not xcodegen:
            print(
                "XcodeGen was not found on PATH.\n"
                "Install: https://github.com/yonaskolb/XcodeGen  (e.g. `brew install xcodegen`)\n"
                "Or re-run with:\n"
                "  --install-xcodegen        (Homebrew install)\n"
                "  --skip-xcodegen           (expand template only; then run `xcodegen generate` yourself)",
                file=sys.stderr,
            )
            return 2

    try:
        copy_template(template, dest)
        apply_replacements(dest, mapping)
        rename_placeholder_paths(dest, product)
    except OSError as exc:
        print(f"Failed to copy or modify template: {exc}", file=sys.stderr)
        return 1

    if xcodegen is not None:
        completed = run([xcodegen, "generate"], cwd=dest, check=False)
        if completed.stdout:
            print(completed.stdout.rstrip())
        if completed.stderr:
            print(completed.stderr.rstrip(), file=sys.stderr)
        if completed.returncode != 0:
            return completed.returncode

    if not args.no_git:
        init = run(["git", "init"], cwd=dest, check=False)
        if init.returncode != 0:
            print("Note: `git init` failed or git is not installed; skipped repository setup.", file=sys.stderr)
        else:
            run(["git", "add", "-A"], cwd=dest, check=False)
            commit = run(
                ["git", "commit", "-m", f"Initial commit (ios-app-scaffold): {product}"],
                cwd=dest,
                check=False,
            )
            if commit.returncode != 0:
                print(
                    "Note: `git commit` failed (configure `git user.name` / `user.email`, or commit manually).",
                    file=sys.stderr,
                )

    xcodeproj = dest / f"{product}.xcodeproj"
    if xcodegen is not None:
        write_template_macros(xcodeproj, args.file_header)
        print(f"Created:\n  {dest}\nXcode project:\n  {xcodeproj}")
    else:
        print(
            f"Created:\n  {dest}\n"
            "Generate the Xcode project with:\n"
            f"  cd {dest} && xcodegen generate",
        )

    if args.open:
        if xcodeproj.is_dir():
            subprocess.run(["open", str(xcodeproj)], check=False)
        else:
            print("Skipping --open until `xcodegen generate` has been run.", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
