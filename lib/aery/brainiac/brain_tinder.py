import random

from lib.tools.standard import *
from itertools import permutations
import networkx as nx
from matplotlib import pyplot as plt
import seaborn as sns
from lib.aery.brainiac.factory import BrainFactory
from lib.aery.brainiac.friendster_factory import FriendsterFactory


def simulate_conversations(G, number_of_cycles_to_simulate, reevaluate_every_n_cycles):
    for i in range(number_of_cycles_to_simulate):
        # Periodic re-evaluation of connections
        if i % reevaluate_every_n_cycles == 0 and i != 0:
            reevaluate_connections(G)

        # Regular conversation simulation
        for person1, person2 in list(G.edges()):  # Use list to avoid modification issues during iteration
            if (person1, person2) in G.edges() and (person2, person1) in G.edges():
                # They talk to each other if they are mutually connected
                message_from_p1 = G.nodes[person1]['brain'].say()
                message_from_p2 = G.nodes[person2]['brain'].say()
                G.nodes[person2]['brain'].read_text(message_from_p1)
                G.nodes[person1]['brain'].read_text(message_from_p2)


def reevaluate_connections(G):
    # Re-ask the connection question for each pair of nodes
    for person1, person2 in permutations(G.nodes, 2):
        answer, confidence = G.nodes[person1]['brain'].ask_multiple_choice(
            f"Do you want to continue connecting with {person2}", ["Y", "N"])
        # Adjust the graph based on the new answer
        if answer == 'N':
            if G.has_edge(person1, person2):
                G.remove_edge(person1, person2)
        else:
            if not G.has_edge(person1, person2):
                G.add_edge(person1, person2, weight=confidence)


def create_network(friendsters):
    G = nx.Graph()
    for friendster in friendsters:
        G.add_node(friendster.name, brain=friendster.brain)

    for person1, person2 in permutations(friendsters, 2):
        answer, confidence = person1.brain.ask_multiple_choice(f"Do you want to connect with {person2.name}", ["Y", "N"])
        if answer == 'Y':
            G.add_edge(person1.name, person2.name, weight=confidence)
    return G


def sample_and_visualize_subgraph(G, sample_size=10, experiment_number=0):
    # Set the random seed for reproducibility
    random.seed(42)
    if len(G.nodes()) > sample_size:
        sampled_nodes = random.sample(G.nodes(), sample_size)
        subgraph = G.subgraph(sampled_nodes).copy()
        visualize_network(subgraph, n=experiment_number)
    else:
        print("Not enough nodes to sample from.")

def visualize_network(G, n=0):
    # Set the size of the poster
    plt.figure(figsize=(24, 36))  # Dimensions in inches for a large poster
    pos = nx.spring_layout(G, seed=42)  # Consistent layout for visualization
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=500, edge_color='gray', width=2, font_size=9, font_weight='bold')
    plt.title("Friendster Network Visualization")

    # Ensure the directory exists
    directory = make_path_exist(relative_project_temp_path(), 'posters')

    # Save the figure to a file
    plt.savefig(f"{directory}/network_poster_{n}.png", format='png', dpi=300)
    plt.close()  # Close the figure to free up memory

if __name__ == "__main__":
    change_to_project_root()
    directory = "../../Obsidian"
    print(os.listdir(directory))
    brain_factory = BrainFactory(number_of_brains=50)
    friendster_factory = FriendsterFactory(directory, brain_factory)
    network = create_network(friendster_factory)
    number_of_experiments = 10
    for experiment_number in range(number_of_experiments):
        simulate_conversations(network, 20, 10)

        # Sample and visualize a subgraph of 10 friendsters, stable sampling
        sample_and_visualize_subgraph(network, 10, experiment_number)


