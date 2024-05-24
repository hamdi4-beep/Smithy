import random

import networkx as nx

from lib.aery.friendsters.friendster_factory import FriendsterFactory
from lib.tools.godokenkyu import Permutations
from lib.tools.standard import *


def simulate_conversations(G, number_of_cycles_to_simulate=100, reevaluate_every_n_cycles=10,
                           number_of_conversations_per_cycle=10):
    edge_list = list(G.edges())
    failed_conversations = 0
    successful_conversations = 0
    for i in range(number_of_cycles_to_simulate):
        # Periodic re-evaluation of connections
        if i % reevaluate_every_n_cycles == 0 and i != 0:
            reevaluate_connections(G)

        # Regular conversation kankei_force_simulation
        for conversation_number in range(number_of_conversations_per_cycle):
            # Select a random edge from the graph for the conversation
            person1, person2 = random.choice(edge_list)

            # They talk to each other if they are mutually connected
            if G.has_edge(person1, person2) and G.has_edge(person2, person1):
                message_from_p1 = G.nodes[person1]['friendster'].talk(max_chars=5000)
                message_from_p2 = G.nodes[person2]['friendster'].talk(max_chars=5000)
                G.nodes[person2]['brain'].read_text(message_from_p1)
                G.nodes[person1]['brain'].read_text(message_from_p2)
                successful_conversations += 1
            else:
                failed_conversations += 1
        if successful_conversations <= 0:
            print(f'Successful Conversations: {successful_conversations} Failed conversations: {failed_conversations}')


def reevaluate_connections(G):
    # Re-ask the connection question for each pair of nodes
    # print("Reevaluating connections...")
    perms = Permutations(G.nodes, 2)
    # Sample a random percentage
    for _ in range(chaos_helper.randint(1, 100)):
        one_percent = len(perms) // 100
        # Sample one percent N times
        for i in range(one_percent):
            person1, person2 = perms.random_selection()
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
    for i, friendster in tqdm(enumerate(friendsters), 'Creating Friendsters'):
        # if i >= friendsters.brain_factory.number_of_brains:
        #     break
        G.add_node(friendster.name, brain=friendster.brain, friendster=friendster)

    nodes_list = list(G.nodes())
    for node1, node2 in tqdm(Permutations(nodes_list, 2), 'Building social graph'):
        person1 = G.nodes[node1]['friendster']
        person2 = G.nodes[node2]['friendster']
        answer, confidence = person1.brain.ask_multiple_choice(f"Do you want to connect with {person2.name}", ["Y", "N"])
        if answer == 'Y':
            G.add_edge(person1.name, person2.name, weight=confidence)
    return G


def sample_and_visualize_subgraph(G, sample_size=10, experiment_number=0):
    # Set the random seed for reproducibility
    random.seed(42)
    if len(G.nodes()) > sample_size:
        sampled_nodes = random.sample(list(G.nodes()), sample_size)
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

    # Ensure the image_directory exists
    directory = make_path_exist(relative_project_temp_path(), 'posters', 'social_network1')

    # Save the figure to a file
    plt.savefig(f"{directory}/network_poster_{n}.png", format='png', dpi=300)
    plt.close()  # Close the figure to free up short_term_memory

if __name__ == "__main__":
    change_to_project_root()
    directory = "../../Obsidian"
    print(os.listdir(directory))
    brain_factory = BrainFactory(number_of_brains=50)
    friendster_factory = FriendsterFactory(directory, brain_factory)
    network = create_network(friendster_factory)
    number_of_experiments = 10_000
    for experiment_number in tqdm(range(number_of_experiments), "Simulating conversations"):
        simulate_conversations(network, 20, 10)

        # Sample and visualize a subgraph of 10 friendsters, stable sampling
        sample_and_visualize_subgraph(network, 10, experiment_number)

        # Save the brains
        for node in network.nodes():
            friendster = network.nodes[node]['friendster']
            friendster.save()
