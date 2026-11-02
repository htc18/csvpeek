# Changelog

All notable changes to this project are documented in this file.

## [0.3.1] - 2026-12-08

### Fixed

- Preserve numeric suffixes when two headers normalise to the same name
- Ignore a UTF-8 BOM when reading with `utf-8-sig`

## [0.3.0] - 2026-11-19

### Added

- `--clean` flag to normalise headers and drop empty / duplicate rows
- `--out` flag to write the cleaned rows to a new CSV file
- `--delimiter` option for semicolon and tab separated files

## [0.1.0] - 2026-11-02

### Added

- Initial release: CSV preview table with column alignment
- `--rows` option to limit preview length
