# csvpeek

A tiny, zero-dependency command-line tool to preview and clean CSV files.

`csvpeek` is for the quick look before you open a spreadsheet: it prints a
readable table, then optionally trims cells, normalises headers and removes
empty or duplicate rows. It only uses the Python standard library.

## Features

- Preview the first N rows in aligned columns
- Trim whitespace, normalise headers, drop empty and duplicate rows
- Handles quoted fields and custom delimiters
- Works on Python 3.9+ on Windows, macOS and Linux

## Install

```bash
pip install -e .
```

Or run it straight from the checkout without installing:

```bash
python -m csvpeek examples/messy.csv --rows 5
```

## Usage

```bash
# Preview the first 10 rows
csvpeek examples/messy.csv

# Clean the file and write the result
csvpeek examples/messy.csv --clean --out cleaned.csv

# Semicolon separated file, first 3 rows
csvpeek export.csv --delimiter ";" --rows 3
```

Output after `--clean`:

```
full_name     e_mail             signup_source
Ada Lovelace  ada@example.com    newsletter
Grace Hopper  grace@example.com  referral
```

## Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT
