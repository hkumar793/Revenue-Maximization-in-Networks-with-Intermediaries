import numpy as np

def calculate_optimal_reserve_price(buyer_distribution):
    """
    Calculates the optimal reserve price for a single item auction.
    Assumes a uniform distribution of buyer valuations.

    Args:
        buyer_distribution (tuple): A tuple (low, high) representing
                                    the uniform distribution U[low, high].

    Returns:
        float: The optimal reserve price.
    """
    low, high = buyer_distribution
    # The optimal reserve price for a uniform distribution is the midpoint of the interval [low, high].
    # In a broader sense, it is derived by maximizing (v - r) * F(v), where F is the cumulative distribution function.
    # For a uniform distribution, this simplifies to the midpoint of the support.
    return (low + high) / 2

def calculate_expected_revenue(buyer_distribution, reserve_price):
    """
    Calculates the expected revenue from a single-item auction.

    Args:
        buyer_distribution (tuple): A tuple (low, high) for U[low, high].
        reserve_price (float): The reserve price set by the seller.

    Returns:
        float: The expected revenue.
    """
    low, high = buyer_distribution
    if reserve_price < low:
        # If reserve price is below the lowest possible bid, expected revenue is the average value.
        return (low + high) / 2
    elif reserve_price > high:
        # If reserve price is above the highest possible bid, no one will buy.
        return 0.0
    else:
        # For a uniform distribution, the expected revenue is the product of
        # the probability of a sale (1 - F(r)) and the expected payment given a sale.
        # This simplifies to: reserve_price * (1 - P(v < r)) + expected_value_above_r * P(v > r)
        # Which further simplifies for a uniform distribution to: (high - reserve_price) * reserve_price / (high - low)
        return ((high - reserve_price) / (high - low)) * reserve_price