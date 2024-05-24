class PromptCombinationExclusion:
    def __init__(self, keys, values):
        self.exclusions = {}
        for key, value in zip(keys, values):
            self.exclusions[key] = value


class FieldItem:
    def __init__(self, field_name, items, node_path):
        self.field_name = field_name
        self.items = items
        self.node_path = node_path

    @property
    def json(self):
        return {
            "field_name": self.field_name,
            "items": self.items,
            "node_path": self.node_path
        }


class Edge:
    def __init__(self, source_field, source_node_id, destination_field, destination_node_id):
        self.source = {'field': source_field, 'node_id': source_node_id}
        self.destination = {'field': destination_field, 'node_id': destination_node_id}

    @property
    def json(self):
        return {
            "source": self.source,
            "destination": self.destination
        }


class Node:
    def __init__(self, node_id, node_type, is_intermediate=False, **kwargs):
        self.id = node_id
        self.type = node_type
        self.is_intermediate = is_intermediate
        self.properties = kwargs

    @property
    def json(self):
        return {
            "id": self.id,
            "type": self.type,
            "is_intermediate": self.is_intermediate,
            **self.properties
        }


class Graph:
    def __init__(self, graph_id, nodes, edges):
        self.id = graph_id
        self.nodes = {node.id: node for node in nodes}
        self.edges = edges

    @property
    def json(self):
        return {
            "id": self.id,
            "nodes": {node_id: node.json for node_id, node in self.nodes.items()},
            "edges": [edge.json for edge in self.edges]
        }


class Batch:
    def __init__(self, data, graph, runs):
        self.data = [[item.json for item in group] for group in data]
        self.graph = graph
        self.runs = runs

    @property
    def json(self):
        return {
            "data": self.data,
            "graph": self.graph.json,
            "runs": self.runs
        }


class PostData:
    def __init__(self, batch, prepend):
        self.batch = batch
        self.prepend = prepend

    @property
    def json(self):
        return {
            "batch": self.batch.json,
            "prepend": self.prepend
        }
