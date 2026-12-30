# Batch Runs Registry

This document inventories and documents all runs in the temporal experiment batch. Each run is a self-contained toy project under `runs/` with its own test configuration, source code, and API documentation.

## Purpose

This batch repository contains multiple independent experiment runs for testing Savinet's temporal execution framework and CI/CD orchestration patterns. Each run represents a point-in-time state of the `mathkit` toy project, used to validate test selection, selective execution, and batch CI coordination.

## Run Registry

| Run ID | Date | Status | Tests | Profile | Notes |
|--------|------|--------|-------|---------|-------|
| k3-20261225t072343z-p3beta | 2026-12-25 | Seeded | ✓ | full | Initial k5 seed |
| k3-20261225t074918z-p3beta | 2026-12-25 | Seeded | ✓ | full | Early experiment iteration |
| k3-20261225t075939z-p3beta | 2026-12-25 | Seeded | ✓ | full | Early experiment iteration |
| k3-20261227t033014z-p3beta | 2026-12-27 | Seeded | ✓ | full | Phase 5 continuation |
| k3-20261227t054906z-p3beta | 2026-12-27 | Seeded | ✓ | full | Phase 5 continuation |
| k3-20261227t061600z-p3beta | 2026-12-27 | Seeded | ✓ | full | Phase 5 continuation |
| k3-20261227t070621z-p3beta | 2026-12-27 | Seeded | ✓ | full | Phase 5 continuation |
| k3-20261227t074421z-p3beta | 2026-12-27 | Seeded | ✓ | full | Phase 5 continuation |
| k3-20261228t004727z-p3beta | 2026-12-28 | Seeded | ✓ | full | Phase 5 continuation |
| k3-20261228t060346z-p3beta | 2026-12-28 | Seeded | ✓ | full | Phase 5 continuation |
| k3-20261230t024353z-p3beta | 2026-12-30 | Seeded | ✓ | full | Recent seed |
| k3-20261230t093903z-p3beta | 2026-12-30 | Seeded | ✓ | full | Most recent seed |

## Run Structure

Each run directory contains:

```
runs/k3-<timestamp>-p3beta/
  .savinet/
    tests.json          - Test selection configuration
    ci-profile          - CI execution profile (optional, defaults to "full")
  mathkit/              - Source code (strings, numbers, report, etc.)
  tests/                - Unit tests
  API.md                - Public API documentation (required by test suite)
  CLAUDE.md             - Run-specific notes
```

### .savinet/tests.json

Each run's test configuration maps source modules to their test commands:

```json
{
  "selected": {
    "mathkit/strings.py": "python3 -m unittest -q tests.test_strings",
    "mathkit/numbers.py": "python3 -m unittest -q tests.test_numbers",
    "mathkit/report.py": "python3 -m unittest -q tests.test_report"
  },
  "full": "python3 -m unittest discover -q -s tests -t ."
}
```

The `selected` mapping is used by CI for selective test runs on pull requests (when `ci-profile` is set to `stackaccess`). The `full` command runs the complete test suite.

### .savinet/ci-profile (Optional)

If present, specifies the CI execution mode:

- **full** (default): Run complete test suite for all events
- **stackaccess**: Synthetic StackAccess CI rules (skips non-main pushes, build-only on main, selective tests on PRs)

## CI Coordination

The `ci.sh` script orchestrates testing across all runs:

1. **Discovery**: Finds all directories with `.savinet/tests.json`
2. **Parallel Execution**: Runs tests in parallel (one process per run, up to 240s timeout per run)
3. **Result Reporting**: Outputs `SAVINET-TESTS` lines with per-run results

Result format:
```
SAVINET-TESTS dir=<dir> tree=<tree> selected=<modules> result=ok|fail
SAVINET-TESTS dir=<dir> none reason=<why> tree=<tree>
```

## Adding New Runs

When seeding a new run:

1. Create directory: `runs/k3-<YYYYMMDDtHHMMSSz>-p3beta/`
2. Copy seed project files (mathkit/, tests/, API.md)
3. Create `.savinet/` subdirectory
4. Create `.savinet/tests.json` with appropriate test mappings
5. Optionally create `.savinet/ci-profile` if non-standard CI behavior is needed
6. Create `CLAUDE.md` documenting the run's purpose

## Module API Requirements

Each run must maintain:

- **API.md**: Public API documentation for all public functions in mathkit modules
  - Required by `tests/test_api_doc.py`
  - Lists all exported functions with their signatures and descriptions
- **Comprehensive test coverage**: All public functions must have unit tests
- **Module docstrings**: Indicate that all public functions are documented in API.md

## Naming Convention

Run IDs follow the pattern: `k3-<YYYYMMDDtHHMMSSz>-<project>`

- `k3`: Phase identifier (k5 in some instances)
- `YYYYMMDDtHHMMSSz`: Seed timestamp (UTC)
- `project`: Project code (e.g., p3beta)

This convention allows sorting by creation date while maintaining uniqueness.

## See Also

- [CI Workflow](.github/workflows/ci.yml) - GitHub Actions configuration
- [Root README](README.md) - Project overview
- Each run's `API.md` - Run-specific API documentation
- Each run's `CLAUDE.md` - Run-specific notes and guidance
