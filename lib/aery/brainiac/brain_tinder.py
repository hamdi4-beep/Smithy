from lib.tools.standard import *
from itertools import permutations
import networkx as nx
from matplotlib import pyplot as plt
import seaborn as sns
from lib.aery.brainiac.factory import BrainFactory
from lib.aery.brainiac.friendster_factory import FriendsterFactory


def create_network(friendsters):
    G = nx.Graph()
    for friendster in friendsters:
        G.add_node(friendster.name, brain=friendster.brain)

    for person1, person2 in permutations(friendsters, 2):
        answer, confidence = person1.brain.ask_multiple_choice(f"Do you want to connect with {person2.name}", ["Y", "N"])
        if answer == 'Y':
            G.add_edge(person1.name, person2.name, weight=confidence)
    return G
def visualize_network(G):
    plt.figure(figsize=(12, 12))
    pos = nx.spring_layout(G, seed=42)  # For consistent layout
    nx.draw(G, pos, with_labels=True, font_weight='bold', node_color='skyblue', node_size=500, font_size=9)
    plt.title("Friendster Network Visualization")
    plt.show()

if __name__ == "__main__":
    change_to_project_root()
    directory = "../../Obsidian"
    print(os.listdir(directory))
    brain_factory = BrainFactory(number_of_brains=50_000)
    friendster_factory = FriendsterFactory(directory, brain_factory)
    network = create_network(friendster_factory)
    #visualize_network(network)  # Visualize the network using the defined function