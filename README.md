# Revenue Maximization in Networks with Intermediaries

## Overview
This project models and solves the problem of maximizing the expected revenue from selling a single indivisible item through a social network of intermediaries. It combines principles from Myerson's auction theory with network optimization to find the most profitable path from a seller to a buyer, accounting for transaction costs at each intermediary.

## Core Concepts
* **Myerson's Auction Theory:** The core of the revenue maximization framework. We use it to determine the optimal reserve price for a potential sale, which is a key component of the expected revenue calculation.
* **Network Analysis:** The problem is represented as a directed graph where nodes are agents (seller, intermediaries, buyers) and edges are potential transactions with associated costs.
* **Optimization:** The goal is to find the path from the seller to a buyer that maximizes the expected revenue (gross revenue from the sale minus total transaction costs).

## Project Structure
* `myerson_auction.py`: Contains functions for calculating the optimal reserve price and expected revenue based on buyer value distributions.
* `network_model.py`: Defines the `Graph` class and methods for building and traversing the network.
* `revenue_maximizer.py`: Implements the main optimization algorithm to find the revenue-maximizing path.
* `simulation.py`: A module for running simulations to test and validate the framework under various conditions.
* `main.py`: The main script to run the program, set up the network, and display the results.

## Getting Started
### Prerequisites
* Python 3.x

### Installation
1.  Clone this repository:
    ```sh
    git clone https://github.com/hkumar793/Revenue-Maximization-in-Networks-with-Intermediaries
    cd Revenue-Maximization-in-Networks-with-Intermediaries
    ```
### Usage
1.  Run the main script to see a sample network and the calculated optimal path.
    ```sh
    python main.py
    ```

## Example Output