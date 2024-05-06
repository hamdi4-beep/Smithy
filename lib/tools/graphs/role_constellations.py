import networkx as nx

from lib.tools.standard import *


def create_graph(users, roles, groups, channels, user_roles, role_access):
    G = nx.DiGraph()

    # Add nodes with types
    G.add_nodes_from(users, type='user')
    G.add_nodes_from(roles, type='role')
    G.add_nodes_from(groups, type='group')
    G.add_nodes_from(channels, type='channel')

    # First, add edges between users and roles
    for user in users:
        for role in roles:
            G.add_edge(user, role)

    # Second, add edges between roles and groups/channels
    for role in roles:
        for group in groups:
            G.add_edge(role, group)
        for channel in channels:
            G.add_edge(role, channel)

    # Third, add edges between groups and channels
    for group in groups:
        for channel in channels:
            G.add_edge(group, channel)

    # Now add color attribute based on conditions
    for u, v, d in G.edges(data=True):
        if G.nodes[u]['type'] == 'user' and v in user_roles[u]:
            d['color'] = 'green'
        elif G.nodes[u]['type'] == 'role' and (v in role_access[u]):
            d['color'] = 'green'
        elif G.nodes[u]['type'] == 'group' and G.nodes[v]['type'] == 'channel':
            d['color'] = 'blue'
        else:
            d['color'] = 'red'

    return G


# Example usage
users = ['user1', 'user2']
roles = ['role1', 'role2']
groups = ['group1', 'group2']
channels = ['channel1', 'channel2']
user_roles = {
    'user1': ['role1'],
    'user2': ['role2']
}
role_access = {
    'role1': ['group1', 'channel1'],
    'role2': ['group2', 'channel2']
}

G = create_graph(users, roles, groups, channels, user_roles, role_access)

print(G.edges(data=True))

# For a visual representation:
nx.draw(G, with_labels=True, edge_color=[G[u][v]['color'] for u, v in G.edges])
plt.show()
