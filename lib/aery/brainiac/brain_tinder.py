from itertools import permutations
import networkx as nx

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

if __name__ == "__main__":
    directory = "path_to_your_vault_directory"
    brain_factory = BrainFactory(number_of_brains=50_000)
    friendster_factory = FriendsterFactory(directory, brain_factory)
    network = create_network(friendster_factory)
    # Now `network` is ready to be used for further analysis or visualization.