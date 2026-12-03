import tomllib
from pathlib import Path
from typing import Any

from semver import Version


def _get_semver(pyproject_dict: dict[str, Any]) -> Version:
    version_str = pyproject_dict["project"]["version"]
    version_semver = Version.parse(version_str)
    return version_semver


def _read_toml(filepath: Path | str) -> dict[str, Any]:
    with Path(filepath).open("rb") as file:
        toml = tomllib.load(file)
    return toml


def validate_semver_bump(old_toml_path: Path | str, new_toml_path: Path | str):
    old_semver = _get_semver(_read_toml(old_toml_path))
    new_semver = _get_semver(_read_toml(new_toml_path))

    if new_semver <= old_semver:
        raise ValueError(f"semver not bumped: {old_semver} → {new_semver}")

    print(f"semver bumped: {old_semver} → {new_semver}")
