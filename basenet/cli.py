from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .generator import generate_graph


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="basenet",
        description="Generate random baseline network topologies (undirected graphs).",
    )
    parser.add_argument("--nodes", type=int, default=20, help="Number of nodes (default: 20)")
    parser.add_argument(
        "--p",
        type=float,
        default=0.15,
        help="Edge probability between any pair of nodes (default: 0.15)",
    )
    parser.add_argument("--seed", type=int, default=None, help="Optional seed for reproducibility")
    parser.add_argument(
        "--no-connect",
        action="store_true",
        help="Do not force connectivity (by default a spanning tree is added)",
    )
    parser.add_argument(
        "--prefix",
        type=str,
        default="n",
        help="Node name prefix (default: n)",
    )
    parser.add_argument(
        "--out",
        type=str,
        default="-",
        help="Output path. Use '-' for stdout (default: -)",
    )
    parser.add_argument(
        "--indent",
        type=int,
        default=2,
        help="JSON indentation (default: 2)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = build_parser().parse_args(argv)

    graph = generate_graph(
        num_nodes=args.nodes,
        edge_probability=args.p,
        seed=args.seed,
        ensure_connected=not args.no_connect,
        prefix=args.prefix,
    )

    payload = graph.to_json(indent=args.indent)

    if args.out == "-":
        sys.stdout.write(payload + "\n")
        return 0

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(payload + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
