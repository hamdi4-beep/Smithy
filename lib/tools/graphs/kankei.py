"""
Kankei (Japanese): Connections
"""
import colorsys
import random

import networkx as nx

from lib.simulrunner.simulation.physics.physics_body import Particle
from lib.tools.godokenkyu import Permutations
from lib.tools.standard import *


class Kankei:
    def __init__(self, image_directory='social_network'):
        self.network = nx.DiGraph()  # Use a directed graph to manage relationships
        self.image_directory = make_path_exist(relative_project_temp_path(), 'posters', image_directory)
        self.graph_directory = make_path_exist(relative_project_temp_path(), 'graphs')
        self.visualizer = KankeiVisualizer(self, self.image_directory)

    def save(self):
        quickwrite(self.network, filename='kankei.pkl', directory_path=self.graph_directory)

    def load(self):
        self.network = quickload('kankei.pkl', directory_path=self.graph_directory)

    def create_network(self, friendsters):
        for i, friendster in tqdm(enumerate(friendsters), 'Creating Friendsters'):
            position = [chaos_helper.randint(0, 1000) for dimension in ['x', 'y', 'z']]
            velocity = [chaos_helper.randint(0, 1000) for dimension in ['x', 'y', 'z']]
            particle = Particle(mass=10, position=position, velocity=velocity)
            self.add_friendster(friendster, particle)

        nodes_list = list(self.network.nodes())
        for node1, node2 in tqdm(Permutations(nodes_list, 2), 'Building social graph'):
            person1 = self.network.nodes[node1]['friendster']
            person2 = self.network.nodes[node2]['friendster']
            answer, confidence = person1.brain.ask_multiple_choice(f"Do you want to connect with {person2.name}",
                                                                   ["Y", "N"])
            if answer == 'Y':
                self.add_connection(node1, node2, confidence)  # Directional connection based on individual decision

    def add_friendster(self, friendster, particle):
        # Calculate the hue based on the friendster's extroversion
        self.network.add_node(friendster.name, extroversion=friendster.extroversion,
                              position=particle.position, color=friendster.color, friendster=friendster,
                              particle=particle)

    def extroversion_to_hue(self, extroversion):
        # Map extroversion from -1 to 1 to a hue from 0 to 0.83 (0 to 300 degrees)
        return (extroversion + 1) * 0.415  # Scale and offset to map -1 to 1 into 0 to 0.83

    def remove_friendster(self, friendster_name):
        # Remove a Friendster from the network
        self.network.remove_node(friendster_name)

    def add_connection(self, from_friendster, to_friendster, friendliness):
        # Add a directed connection from one Friendster to another
        hue = self.friendliness_to_color(friendliness)
        # print(f"Adding edge from {from_friendster} to {to_friendster}")
        self.network.add_edge(from_friendster, to_friendster, friendliness=friendliness, color=hue)

    def remove_connection(self, from_friendster, to_friendster):
        # Remove a directed edge, respecting the direction of the relationship
        if self.network.has_edge(from_friendster, to_friendster):
            self.network.remove_edge(from_friendster, to_friendster)

    def simulate_conversations(self, number_of_cycles_to_simulate=100, reevaluate_every_n_cycles=10,
                               number_of_conversations_per_cycle=10):
        """
        Simulate a specified number of conversations for each cycle, reevaluating connections periodically.
        """
        for i in range(number_of_cycles_to_simulate):
            if len(self.network.edges()) == 0:
                print("No conversations possible; network is empty.")
                break

            # Periodic re-evaluation of connections
            if i % reevaluate_every_n_cycles == 0 and i != 0:
                self.reevaluate_connections()

            edge_list = list(self.network.edges())

            for _ in range(number_of_conversations_per_cycle):
                if not edge_list:  # Check if the edge list is empty
                    break
                person1, person2 = chaos_helper.choice(edge_list)

                # Check for mutual connection
                if self.network.has_edge(person1, person2) and self.network.has_edge(person2, person1):
                    self.converse(person1, person2)

    def converse(self, from_friendster, to_friendster):
        person1 = self.network.nodes[from_friendster]['friendster']
        person2 = self.network.nodes[to_friendster]['friendster']

        message1 = person1.talk()
        message2 = person2.talk()

        person1.listen(message1)
        person2.listen(message2)

    def reevaluate_connections(self):
        # Re-ask the connection question for each pair of nodes
        # print("Reevaluating connections...")
        perms = Permutations(self.network.nodes, 2)
        # Sample a random percentage
        for _ in range(chaos_helper.randint(1, 100)):
            one_percent = len(perms) // 100
            # Sample one percent N times
            for i in range(one_percent):
                person1, person2 = perms.random_selection()
                answer, confidence = self.network.nodes[person1]['friendster'].brain.ask_multiple_choice(
                    f"Do you want to continue connecting with {person2}", ["Y", "N"])
                # Adjust the graph based on the new answer
                if answer == 'N':
                    if self.network.has_edge(person1, person2):
                        self.network.remove_edge(person1, person2)
                else:
                    if not self.network.has_edge(person1, person2):
                        self.add_connection(person1, person2, confidence)

    def friendliness_to_color(self, friendliness):
        # Convert friendliness (-1 to 1) to a color value (red to green)
        hue = (friendliness + 1) / 2  # Normalize friendliness to 0-1
        return colorsys.hsv_to_rgb(hue, 1, 1)  # Full saturation and brightness


class KankeiVisualizer:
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
        # Close the plot to free up memory.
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


if __name__ == "__main__":
    # Example initialization and operations
    kankei = Kankei()
    # Further implementation needed to define Friendsters and how to add, manage them in the network.
