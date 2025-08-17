import random
from network_model import Graph
from revenue_maximizer import find_max_revenue_path

def run_simulation(num_runs, network_config, buyer_distribution_range):
    """
    Runs a simulation of the revenue maximization problem over multiple trials.

    Args:
        num_runs (int): The number of simulation trials to run.
        network_config (dict): A dictionary describing the base network structure.
                               Example: {'edges': [('A', 'B'), ('B', 'C')]}
        buyer_distribution_range (tuple): A tuple of (min_low, max_high) to
                                          randomly generate buyer distributions.

    Returns:
        list: A list of dictionaries, where each dictionary contains the results
              of one simulation run.
    """
    simulation_results = []
    
    print(f"Starting a simulation with {num_runs} trials...")

    for i in range(num_runs):
        print(f"\n--- Trial {i+1}/{num_runs} ---")
        
        # 1. Create a new graph for each trial
        network = Graph()
        for node_id, node_type in network_config['nodes'].items():
            network.add_node(node_id, node_type)

        # 2. Randomly assign transaction costs to edges
        # Costs are a proxy for forwarding fees, etc.
        randomized_edges = []
        for from_node, to_node in network_config['edges']:
            cost = random.uniform(1.0, 5.0)  # Random cost between $1 and $5
            network.add_edge(from_node, to_node, cost)
            randomized_edges.append((from_node, to_node, cost))

        # 3. Randomly generate buyer valuation distributions
        random_buyer_distributions = {}
        min_low, max_high = buyer_distribution_range
        for buyer_id in network_config['buyers']:
            low_val = random.uniform(min_low, max_high)
            high_val = random.uniform(low_val, max_high)
            random_buyer_distributions[buyer_id] = (low_val, high_val)

        # 4. Run the main algorithm with the randomized data
        optimal_path_details = find_max_revenue_path(network, network_config['seller'], random_buyer_distributions)

        # 5. Store the results for this trial
        trial_results = {
            'trial_number': i + 1,
            'optimal_path_info': optimal_path_details,
            'randomized_costs': randomized_edges,
            'randomized_distributions': random_buyer_distributions
        }
        simulation_results.append(trial_results)
        
        # Print results of the current trial
        if optimal_path_details['path']:
            print(f"Optimal Path: {' -> '.join(optimal_path_details['path'])}")
            print(f"Max Revenue: ${optimal_path_details['max_expected_revenue']:.2f}")
        else:
            print("No profitable path found.")

    return simulation_results

# Example of how to use the simulation function
if __name__ == "__main__":
    # Define a base network configuration
    base_network = {
        'nodes': {
            'seller': 'seller',
            'intermediary_A': 'intermediary',
            'intermediary_B': 'intermediary',
            'buyer_1': 'buyer',
            'buyer_2': 'buyer',
            'buyer_3': 'buyer'
        },
        'edges': [
            ('seller', 'intermediary_A'),
            ('seller', 'intermediary_B'),
            ('intermediary_A', 'buyer_1'),
            ('intermediary_A', 'buyer_2'),
            ('intermediary_B', 'buyer_2'),
            ('intermediary_B', 'buyer_3')
        ],
        'seller': 'seller',
        'buyers': ['buyer_1', 'buyer_2', 'buyer_3']
    }
    
    # Define the range for buyer valuations
    distribution_range = (5, 30) # Buyer valuations will be in the range U[5, 30]

    # Run the simulation for 10 trials
    simulation_data = run_simulation(10, base_network, distribution_range)

    # You can now analyze the simulation_data list to see how often
    # certain paths were optimal, the average revenue, etc.
    total_revenue = sum(run['optimal_path_info']['max_expected_revenue'] for run in simulation_data if run['optimal_path_info']['path'])
    average_revenue = total_revenue / len(simulation_data)
    print(f"\n--- Simulation Summary ---")
    print(f"Total revenue across all profitable trials: ${total_revenue:.2f}")
    print(f"Average expected revenue per trial: ${average_revenue:.2f}")