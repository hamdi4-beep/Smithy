class Force:
    def __init__(self, weight=1.0):
        self.weight = weight

    def __call__(self, node1, node2, positions):
        raise NotImplementedError("This method should be overridden by subclasses.")


class AttractiveForce(Force):
    def __call__(self, node1, node2, positions):
        # Simple linear attraction
        vector = positions[node2] - positions[node1]
        # Apply the weight to the force
        positions[node2] = positions[node2] + vector * self.weight
        return positions


class RepulsiveForce(Force):
    def __call__(self, node1, node2, positions):
        # Simple linear repulsion
        vector = positions[node2] - positions[node1]
        # Apply the weight to the force
        positions[node2] = positions[node2] - vector * self.weight
        return positions