import random

import networkx as nx
from matplotlib import pyplot as plt

from lib.kankei.KankeiVisualizer import KankeiVisualizer
from lib.tools.file_tools.files import make_path_exist


class NetworkXKankeiVisualizer(KankeiVisualizer):
    def __init__(self, kankei_instance, image_directory):
        # Initialize with a reference to the Kankei instance for accessing the network data.
        self.kankei = kankei_instance
        # Ensure the directory for saving images exists and set the path.
        self.image_directory = make_path_exist(image_directory)

    def visualize_network(self, graph=None, n=0):
        # If no specific graph is provided, use the main network from the Kankei instance.
        if graph is None:
            graph = self.kankei.network
        # Set up the figure size for the network visualization.
        plt.figure(figsize=(12, 18))
        # Extract the position of each node for visualization.
        position = {node: (data['position']['x'], data['position']['y']) for node, data in graph.nodes(data=True)}
        # Extract the color of each node for visualization.
        node_colors = [data['color'] for _, data in graph.nodes(data=True)]
        # Draw nodes using the positions and colors.
        nx.draw_networkx_nodes(graph, position, node_color=node_colors, node_size=700)
        # Extract edge data from the graph.
        edges = graph.edges(data=True)
        # Extract colors for each edge.
        edge_colors = [edge[2]['color'] for edge in edges]
        # Draw edges using the extracted positions and edge color information.
        nx.draw_networkx_edges(graph, position, edgelist=[(edge[0], edge[1]) for edge in edges], width=3,
                               edge_color=edge_colors)
        # Draw labels for each node at the specified positions.
        nx.draw_networkx_labels(graph, position, font_size=12, font_family='sans-serif')
        # Set the title of the plot.
        plt.title("Friendster Network Visualization")
        # Format the filename with zero padding and save the figure.
        file_number = str(n).zfill(4)
        plt.savefig(f"{self.image_directory}/network_poster_{file_number}.png", format='png', dpi=300)
        # Close the plot to free up short_term_memory.
        plt.close()

    def sample_and_visualize_subgraph(self, sample_size=10, experiment_number=0):
        # Set a seed for reproducibility of the sample.
        random.seed(42)
        # Ensure there are enough nodes to sample from.
        if len(self.kankei.network.nodes()) > sample_size:
            # Randomly sample a subset of nodes.
            sampled_nodes = random.sample(list(self.kankei.network.nodes()), sample_size)
            # Create a subgraph with the sampled nodes.
            subgraph = self.kankei.network.subgraph(sampled_nodes).copy()
            # Visualize this subgraph using the previously defined visualization method.
            self.visualize_network(subgraph, n=experiment_number)
        else:
            # If not enough nodes to sample, print an error message.
            print("Not enough nodes to sample from.")
