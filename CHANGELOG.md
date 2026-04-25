# Changelog — Cleanix

All notable changes to **Cleanix** will be documented here.

Format: [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)
Versioning: [Semantic Versioning](https://semver.org/spec/v2.0.0.html)

---

## [0.1.0] — 2026-04-25

### Added
- Initial production-ready release of **Cleanix**
- `clean(df, config)` — main cleaning function with 4-stage pipeline
- `suggest_cleaning(df, config)` — preview cleaning actions before applying
- `profile_data(df)` — per-column data profiling
- `CleaningConfig` — fully configurable cleaning behavior
- `Report` — human-readable and JSON-exportable cleaning report
- `calculate_quality_metrics()` — before/after quality comparison
- `format_quality_report()` — formatted quality report string
- Custom exception hierarchy: `CleanixError`, `ValidationError`, `ConfigurationError`, `CleaningError`, `MemoryLimitError`
- Input validation module with column name checks and memory limits
- Comprehensive test suite covering unit, integration, and edge cases
- `.gitignore`, `LICENSE`, `MANIFEST.in`, `CONTRIBUTING.md`, `.pre-commit-config.yaml`

### Pipeline Stages
1. **Duplicates** — exact row deduplication with index reset
2. **Missing Values** — median/mode imputation or column drop
3. **Data Types** — numeric, datetime, and category coercion
4. **Outliers** — IQR-based capping (configurable factor)

### Configuration Options
| Option | Default | Description |
|---|---|---|
| `missing_drop_threshold` | 0.50 | Drop columns with ≥ this fraction missing |
| `numeric_conversion_threshold` | 0.80 | Convert to numeric if ≥ this fraction parseable |
| `datetime_conversion_threshold` | 0.80 | Convert to datetime if ≥ this fraction parseable |
| `category_unique_ratio` | 0.05 | Convert to category if unique ratio ≤ this |
| `outlier_iqr_factor` | 1.5 | IQR multiplier for outlier fences |
| `outlier_min_rows` | 10 | Minimum rows for outlier detection |
| `enable_*` | True | Toggle each pipeline stage on/off |
| `max_memory_mb` | None | Memory limit (None = no limit) |
| `verbose` | False | Enable verbose logging |

### Bug Fixes (vs pre-release)
- Fixed wrong build backend in `pyproject.toml`
- Fixed outlier count using NaN-inclusive mask (now uses dropna'd series)
- Fixed missing threshold using `>` instead of `>=`
- Fixed broad `except Exception` in datetime conversion
- Fixed index not being reset after duplicate removal
- Fixed magic numbers scattered across modules (centralized in `CleaningConfig`)
- Fixed suggester using wrong threshold variable for datetime check

---

## [Unreleased]

### Planned
- CLI interface (`cleanix clean data.csv`)
- Polars/Dask support for large datasets
- HTML report export
- Column-level cleaning rules
- Custom imputation strategies
