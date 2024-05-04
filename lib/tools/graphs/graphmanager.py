import networkx as nx

from lib.charmed.graph_simulation.forces import Chaos
from lib.charmed.objects.PositionComputer import PositionComputer, DeltaComputer
from lib.fractalizer.simulation.space import NDimensionalCoordinates
from lib.tools.standard import *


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
        # Suppose setup involves initializing nodes with NDimensionalCoordinates
        if not self.initialize_as_empty:
            self.initialize_nodes()
            self.initialize_edges()

    def initialize_nodes(self):
        # Assuming each node is initialized with an NDimensionalCoordinates
        for i in range(chaos_helper.randint(1, 100)):  # Randomly decide number of nodes
            initial_position = NDimensionalCoordinates(
                *[chaos_helper.so_random() * 100 for _ in range(self.num_dimensions)])
            print(initial_position)
            delta_computer = DeltaComputer()  # Assume a basic DeltaComputer setup
            node_position_computer = PositionComputer(i, delta_computer, initial_position)
            self.nodes.append(i)
            self.positions[i] = node_position_computer
            self.Graph.add_node(i, position_computer=node_position_computer)

    def compute_position(self, node):
        """ Compute or retrieve the position of a single node """
        if node:
            return node.position
        return None  # Return None if the node is not found

    def initialize_edges(self):
        num_edges = chaos_helper.randint(1, 24)
        for node in chaos_helper.samples(self.nodes, num_edges):
            weight = chaos_helper.so_random()
            self.Graph.add_edge(node,
                                chaos_helper.choice(self.nodes),
                                weight=weight,
                                effect=Chaos)
            self.create_edges(node)

    def create_edges(self, node):
        edge_count = chaos_helper.randint(1, 24)
        node_path = self.chaotic_walk(steps=edge_count, start_node=node)
        weight = chaos_helper.so_random()
        for i in range(len(node_path) - 1):
            self.Graph.add_edge(node_path[i], node_path[i + 1],
                                weight=weight,
                                effect=Chaos
                                )

    def chaotic_walk(self, start_node, steps):
        path = [start_node]
        current_node = start_node
        for _ in range(steps):
            neighbors = [n for _, n in self.Graph.edges(current_node)]
            if not neighbors:
                break
            current_node = chaos_helper.choice(neighbors)
            path.append(current_node)
        return path

    def select_nodes(self):
        all_nodes = list(self.Graph.nodes())
        if not all_nodes:
            print("There are no nodes to select from")
            return None
        node_count = chaos_helper.randint(1, len(all_nodes))
        selected_nodes = chaos_helper.samples(all_nodes, node_count)
        return selected_nodes

    def select_edges(self, node):
        """Select a random subset of edges connected to a given node."""
        connected_edges = list(self.Graph.edges(node))
        if not connected_edges:
            return []
        # Randomly select up to half of the connected edges
        num_to_select = chaos_helper.randint(1, len(connected_edges))
        return [x for x in chaos_helper.samples(connected_edges, num_to_select)]
