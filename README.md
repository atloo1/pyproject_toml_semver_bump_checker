# pyproject-toml-semver-bump-checker

ensure new pyproject TOML's semver > old pyproject's

## use

### python
```python
from pyproject_toml_semver_bump_checker.main import validate_semver_bump

validate_semver_bump("path/to/old/pyproject.toml", "path/to/new/pyproject.toml")
# semver bumped: 1.0.0 → 1.0.1

validate_semver_bump("path/to/old/pyproject.toml", "path/to/old/pyproject.toml")
# ValueError: semver not bumped: 1.0.0 → 1.0.0
```

### GitHub Actions
```yml
name: semver bump

on:
  pull_request:
    branches: [main]
  merge_group:
    types: [checks_requested]
    branches: [main]

permissions:
  contents: read

jobs:
  semver-bump:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0

      - uses: astral-sh/setup-uv@v10.4.2
        with:
          enable-cache: true

      - name: Run pyproject_toml_semver_bump_checker.main.validate_semver_bump
        env:
          BASE_SHA: ${{ github.event.pull_request.base.sha || github.event.merge_group.base_sha }}
          HEAD_SHA: ${{ github.sha }}
        run: |
          set -euo pipefail

          base_toml_path="$RUNNER_TEMP/base_pyproject.toml"
          head_toml_path="$RUNNER_TEMP/head_pyproject.toml"

          git show "$BASE_SHA:pyproject.toml" > "$base_toml_path"
          git show "$HEAD_SHA:pyproject.toml" > "$head_toml_path"

          uv run \
            --no-project \
            --with "pyproject_toml_semver_bump_checker @ git+https://github.com/atloo1/pyproject_toml_semver_bump_checker.git@main" \
            - "$base_toml_path" "$head_toml_path" \
          <<"PY"
          import sys
          from pyproject_toml_semver_bump_checker.main import validate_semver_bump

          base_toml_path, head_toml_path = sys.argv[1:]
          validate_semver_bump(base_toml_path, head_toml_path)
          PY
```
