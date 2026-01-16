from basenet.generator import generate_graph, is_connected


def test_generate_graph_reproducible():
    g1 = generate_graph(10, edge_probability=0.2, seed=42)
    g2 = generate_graph(10, edge_probability=0.2, seed=42)
    assert g1.nodes == g2.nodes
    assert g1.edges == g2.edges


def test_connected_by_default():
    g = generate_graph(25, edge_probability=0.0, seed=1, ensure_connected=True)
    assert is_connected(g.nodes, g.edges)


def test_not_connected_if_disabled():
    g = generate_graph(25, edge_probability=0.0, seed=1, ensure_connected=False)
    assert is_connected(g.nodes, g.edges) is False
