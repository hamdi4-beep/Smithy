import os
from collections import defaultdict

import networkx as nx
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

        # Step 1: Compute full positions and store them in ndimensionals
        ndimensionals = {node: self.GraphManager.compute_position(data['position_computer'])
                         for node, data in all_nodes if 'position_computer' in data}

        # Step 2: Create positions by slicing each NDimensionalCoordinates object
        positions = {node: [x * 10 for x in nd[:2]] for node, nd in ndimensionals.items()}  # Adjust slice as needed

        # Step 3: Assuming .rgb is a property that gets RGB values from the sliced positions
        selected_colors = [ndimensionals[node].rgb for node in positions if hasattr(ndimensionals[node], 'rgb')]
        color_normed = colors.Normalize()(selected_colors)
        # First, ensure that color_normed is a numpy array
        color_normed = np.array(color_normed)  # Ensure it's an array if it isn't already

        # Now, handle the flattening conditionally
        if color_normed.size > 0 and isinstance(color_normed[0], tuple):
            flat_colors = color_normed.flatten()
        else:
            flat_colors = color_normed
        nx.draw(self.Graph, pos=positions, node_color=flat_colors, with_labels=True)
        plt.title('Network Simulation')
        filepath = os.path.join(self.output_path, f"{str(self.i).zfill(3)}.png")
        print(f'Saving {filepath}')
        plt.savefig(filepath)
        plt.close()

    def step(self):
        selected_nodes = self.GraphManager.select_nodes()
        selected_edges = defaultdict(list)
        if not selected_nodes:
            print("There are no nodes selected")
            return
        for node in selected_nodes:
            selected_edges[node] += self.GraphManager.select_edges(node)

        # Apply effects to the nodes
        for node, edges in selected_edges.items():
            for edge in edges:
                node1, node2 = edge
                edge_dict = self.Graph[node1][node2]
                if 'effect' not in edge_dict:
                    raise ValueError(f"No 'effect' attribute found for edge {edge}!")
                effect_func = edge_dict['effect'](weight=chaos_helper.so_random())
                self.GraphManager.positions = effect_func(node1, node2, self.GraphManager.positions)
        # table = PositionsTable(positions)

        super().step()
        self.i += 1


if __name__ == '__main__':
    db_manager = DBManager('kaizen.db')
    image_manager = ImageManager(longest_side=10000, background_color="white")
    network_simulation = NetworkSimulation(image_manager=image_manager, db_manager=db_manager)
    network_simulation.run(steps=1000, save=True)
