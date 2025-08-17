class Graph:
    def __init__(self):
        self.nodes = {}  # Store nodes: {node_id: {'type': 'seller' or 'intermediary' or 'buyer'}}
        self.adj = {}    # Adjacency list: {node_id: [(neighbor_id, cost), ...]}

    def add_node(self, node_id, node_type):
        """Adds a node to the graph."""
        if node_id not in self.nodes:
            self.nodes[node_id] = {'type': node_type}
            self.adj[node_id] = []

    def add_edge(self, from_node, to_node, cost):
        """Adds a directed edge with a cost."""
        if from_node in self.adj and to_node in self.nodes:
            self.adj[from_node].append({'to': to_node, 'cost': cost})

    def find_all_paths(self, start_node, end_node, path=None, cost=0):
        """
        Recursively finds all paths from a start_node to an end_node.
        Returns a list of dictionaries, where each dict represents a path.
        """
        if path is None:
            path = []
        path = path + [start_node]

        if start_node == end_node:
            return [{'path': path, 'total_cost': cost}]

        if start_node not in self.adj:
            return []

        paths = []
        for edge in self.adj[start_node]:
            neighbor = edge['to']
            edge_cost = edge['cost']
            if neighbor not in path:
                new_paths = self.find_all_paths(neighbor, end_node, path, cost + edge_cost)
                paths.extend(new_paths)
        return paths