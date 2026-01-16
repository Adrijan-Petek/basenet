# BaseNet

BaseNet is a small, dependency-free Python CLI and library for generating **random baseline network topologies** (undirected graphs). It is intended for demos, simulation scaffolding, test data, and quick prototyping.

## Features

- Generate random undirected graphs with configurable node count and edge probability
- Optional **connected-graph** guarantee (spanning tree + random edges)
- Deterministic generation via `--seed`
- JSON output suitable for downstream tooling

## Quick start

### Requirements

- Python 3.10+

### Install (local)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

### Generate a network

Print to stdout:

```bash
basenet --nodes 25 --p 0.12 --seed 7
```

Write to a file:

```bash
basenet --nodes 50 --p 0.08 --seed 123 --out out/topology.json
```

Disable connectivity enforcement:

```bash
basenet --nodes 30 --p 0.05 --no-connect
```

## Output format

The tool outputs JSON with the following schema:

```json
{
  "nodes": ["n0", "n1", "n2"],
  "edges": [["n0", "n1"], ["n1", "n2"]]
}
```

- `nodes` is an ordered list of node IDs
- `edges` is a list of undirected edges represented as pairs

## Development workflow

### Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
pip install -U pytest ruff
```

### Lint

```bash
ruff check .
```

### Run tests

```bash
pytest
```

### Continuous integration

A GitHub Actions workflow is included under `.github/workflows/ci.yml` to run lint and tests on pull requests and on `main`.

## License

MIT
