"""BaseNet: generate random baseline network topologies.

This package provides a small CLI and library helpers to generate random graphs
useful for demos, load-testing, and simulation scaffolding.
"""

from .generator import generate_graph

__all__ = ["generate_graph"]
