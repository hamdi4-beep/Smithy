import os
from collections import defaultdict

import networkx as nx
import numpy as np
from matplotlib import pyplot as plt, colors

from lib.fractalizer.drawing.image_manager import ImageManager
from lib.fractalizer.simulation.simulation import Simulation
from lib.tools.databases.sql.db_manager import DBManager
from lib.tools.graphs.graphmanager import GraphManager
from lib.tools.standard import *


class NetworkSimulation(Simulation):
    def __init__(self, image_manager, db_manager: DBManager, output_path=None):
        if output_path is None:
            output_path = make_path_exist(relative_project_temp_path(), 'simulation', 'network')
        super().__init__(image_manager, output_path)
        self.db_manager = db_manager
        self.GraphManager = GraphManager()  # Create a GraphManager instance with proper initialization
        self.Graph = self.GraphManager.Graph

    def write(self, img_copy):
        plt.figure()
        all_nodes = self.Graph.nodes(data=True)

        # Compute positions based on the current state
        ndimensionals = {node: self.GraphManager.positions[node] for node, data in all_nodes}
        positions = {node: [nd.data[:2]] for node, nd in ndimensionals.items()}  # Simplified to directly use data

        # Extract colors assuming RGB values are part of positions and slice directly applies here
        selected_colors = [nd.data[2:5] for node, nd in
                           ndimensionals.items()]  # Assume RGB values are in dimensions 2-4
        color_normed = colors.Normalize()(np.array(selected_colors).flatten())

        nx.draw(self.Graph, pos=positions, node_color=color_normed, with_labels=True)
        plt.title('Network Simulation')
        filepath = os.path.join(self.output_path, f"{str(self.i).zfill(3)}.png")
        print(f'Saving {filepath}')
        plt.savefig(filepath)
        plt.close()

    def step(self):
        selected_nodes = self.GraphManager.select_nodes()
        if not selected_nodes:
            print("There are no nodes selected")
            return

        selected_edges = defaultdict(list)
        for node in selected_nodes:
            selected_edges[node].extend(self.GraphManager.select_edges(node))

        # Apply effects to the nodes
        for node, edges in selected_edges.items():
            for edge in edges:
                node1, node2 = edge
                edge_data = self.Graph.get_edge_data(node1, node2)
                if 'effect' in edge_data:
                    effect_func = edge_data['effect']
                    effect_func(node1, node2, self.GraphManager.positions)

        super().step()
        self.i += 1


if __name__ == '__main__':
    db_manager = DBManager('kaizen.db')
    image_manager = ImageManager(longest_side=10000, background_color="white")
    network_simulation = NetworkSimulation(image_manager=image_manager, db_manager=db_manager)
    network_simulation.run(steps=1000, save=True)
