from network_model import Graph
from revenue_maximizer import find_max_revenue_path

def main():
    # 1. Initialize the graph
    network = Graph()

    # 2. Add nodes: seller, intermediaries, and buyers
    network.add_node('seller', 'seller')
    network.add_node('intermediary_A', 'intermediary')
    network.add_node('intermediary_B', 'intermediary')
    network.add_node('buyer_1', 'buyer')
    network.add_node('buyer_2', 'buyer')
    network.add_node('buyer_3', 'buyer')

    # 3. Add edges with transaction costs
    network.add_edge('seller', 'intermediary_A', cost=2)
    network.add_edge('seller', 'intermediary_B', cost=3)
    network.add_edge('intermediary_A', 'buyer_1', cost=3)
    network.add_edge('intermediary_A', 'buyer_2', cost=4)
    network.add_edge('intermediary_B', 'buyer_2', cost=2)
    network.add_edge('intermediary_B', 'buyer_3', cost=1)
    
    # 4. Define buyer value distributions
    buyer_distributions = {
        'buyer_1': (10, 20),  # Uniform distribution U[10, 20]
        'buyer_2': (15, 25),  # Uniform distribution U[15, 25]
        'buyer_3': (5, 15),   # Uniform distribution U[5, 15]
    }

    # 5. Run the revenue maximization algorithm
    optimal_path_details = find_max_revenue_path(network, 'seller', buyer_distributions)

    # 6. Print the results
    if optimal_path_details['path']:
        print("Optimal Path Found:")
        print(f"Path: {' -> '.join(optimal_path_details['path'])}")
        print(f"Target Buyer: {optimal_path_details['target_buyer']}")
        print(f"Total Transaction Cost: ${optimal_path_details['total_cost']:.2f}")
        print(f"Expected Gross Revenue (at buyer): ${optimal_path_details['expected_gross_revenue']:.2f}")
        print(f"Maximum Expected Revenue (Net): ${optimal_path_details['max_expected_revenue']:.2f}")
    else:
        print("No profitable path found.")

if __name__ == "__main__":
    main()