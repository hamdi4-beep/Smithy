"""
NOTE: This file doesn't work
Remove this note when fixed, or this file
when no longer needed
"""
import random

import networkx as nx

from lib.simulrunner.simulation import NDimensionalCoordinates
from lib.simulrunner.simulation.physics.forces import AttractiveForce, RepulsiveForce


class GraphManager:
    def __init__(self, initialize_as_empty=False, num_dimensions=6):
        self.num_dimensions = num_dimensions
        self.initialize_as_empty = initialize_as_empty
        self.positions = {}
        self.nodes = []
        self.edges = []
        self.Graph = nx.DiGraph()
        self.setup_graph()

    def setup_graph(self):
        if not self.initialize_as_empty:
            self.initialize_nodes()
            self.initialize_edges()

    def initialize_nodes(self):
        for i in range(random.randint(1, 100)):
            initial_position = NDimensionalCoordinates(*[random.random() for _ in range(self.num_dimensions)])
            self.nodes.append(i)
            self.positions[i] = initial_position
            self.Graph.add_node(i, position_computer=initial_position)

    def select_nodes(self):
        # Select a random subset of nodes; adjust the logic as needed for your kankei_force_simulation
        if not self.nodes:
            return []
        num_selected = random.randint(1, len(self.nodes))  # Random number of nodes to select
        return random.sample(self.nodes, num_selected)

    def initialize_edges(self):
        num_edges = random.randint(1, min(24, len(self.nodes)))
        for _ in range(num_edges):
            from_node = random.choice(self.nodes)
            to_node = random.choice(self.nodes)
            if from_node != to_node:
                self.Graph.add_edge(from_node, to_node, effect=random.choice([AttractiveForce(), RepulsiveForce()]))

    def select_edges(self, node):
        """Select a random subset of edges connected to a given node."""
        connected_edges = [(a, b) for a, b in self.Graph.edges(node)]  # Retrieve edges with data
        if not connected_edges:
            return []
        # Randomly select up to half of the connected edges
        num_to_select = random.randint(1, len(connected_edges))
        return random.sample(connected_edges, num_to_select)[:1]
