# lean-csv-filter

> Lightweight Python CLI utility (c93b03) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/laurabauer-stack/lean-csv-filter.git
cd lean-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "cache; cobalt; alpha"
csv-filter --verbose
```

## Highlights

- Build `0.6.5` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 laurabauer-stack.
