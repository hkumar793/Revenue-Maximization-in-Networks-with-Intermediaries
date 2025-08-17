from network_model import Graph
from myerson_auction import calculate_optimal_reserve_price, calculate_expected_revenue

def find_max_revenue_path(graph, seller_id, buyer_distributions):
    """
    Finds the path that maximizes the net expected revenue.

    Args:
        graph (Graph): The network graph.
        seller_id (str): The ID of the seller node.
        buyer_distributions (dict): A dictionary mapping buyer IDs to their
                                    valuation distributions, e.g., {'buyer_A': (10, 20)}.

    Returns:
        dict: A dictionary containing the details of the optimal path.
    """
    optimal_path_info = {
        'path': None,
        'total_cost': 0,
        'expected_gross_revenue': 0,
        'max_expected_revenue': -float('inf'),
        'target_buyer': None
    }

    # Iterate through each potential buyer
    for buyer_id, distribution in buyer_distributions.items():
        all_paths_to_buyer = graph.find_all_paths(seller_id, buyer_id)

        # For each path, calculate the revenue
        for path_info in all_paths_to_buyer:
            path = path_info['path']
            total_cost = path_info['total_cost']

            # Calculate the optimal reserve price and expected gross revenue for the buyer
            reserve_price = calculate_optimal_reserve_price(distribution)
            expected_gross_revenue = calculate_expected_revenue(distribution, reserve_price)
            
            # The net expected revenue is gross revenue minus costs
            net_revenue = expected_gross_revenue - total_cost

            # Check if this path gives a higher revenue
            if net_revenue > optimal_path_info['max_expected_revenue']:
                optimal_path_info['path'] = path
                optimal_path_info['total_cost'] = total_cost
                optimal_path_info['expected_gross_revenue'] = expected_gross_revenue
                optimal_path_info['max_expected_revenue'] = net_revenue
                optimal_path_info['target_buyer'] = buyer_id

    return optimal_path_info