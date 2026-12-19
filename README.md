# smart-metric-collector

> Lightweight Python CLI utility (8653e0) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/dahlia-oss/smart-metric-collector.git
cd smart-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "charlie| echo| prism"
metric-collector --verbose
```

## Highlights

- Build `0.7.8` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 dahlia-oss.
