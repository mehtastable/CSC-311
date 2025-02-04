# Distance Routing Algorithm Program

In this program I test 3 routing algorithms: Distance-Vector, Dijkstra's Algorithm, and Path-Vector.

## Distance-Vector Routing
Distance Vector Routing
    
    Parameters:
        nodes: Total number of nodes in the network
        edges: Array with known [source][destination][distance] values
        source_node: Starting node for displaying distances
    
    Process:
        1) Initialize distance dictionary
            - If Destination = Current Node -> Distance = 0
            - Else Distance = infinity
        2) Initialize paths dictionary
            - Create an empty array for node/destination
            - For n nodes, there will be n * n empty paths
        3) Create a dictionary for neighbors and fill with known distances
        4) Bellman-Ford Equation
            - Check the distance to destination
            - If new distance < old distance -> update distance and path
            - Since updated, send vector to neighbors
        5) Send distance/path vectors to neighbors
        6) Loop through nodes until no longer updating distance/path vectors
        7) Return values for later computations
            - Not required, but used for testing
        8) Time function execution time
    
    Return:
        distance_vector: Dictionary with distances for each node/destination pair
        paths: Dictionary with paths for each node/destination pair



## Dijkstra's Algorithm
Dijkstras Algorithm
    
    Parameters:
        nodes: Total number of nodes in the network
        edges: Array with known [source][destination][distance] values
        source_node: Starting node for displaying distances
    
    Process:
        1) Create adjacency matrix
        2) Initialize distance dictionary
            - All distances to infinity
            - If node is the source node, set distance to 0
        3) Initiate priority queue
            - Stores nodes and distances
        4) Initialize dictionary for tree
            - Keep track of shortest path tree
        5) Loop through priority queue
            - Check current distance and stored distance
                - Skip if current distance greater than stored distance
            - Check neighbors
                - Update distance and path if shorter
        6) Function to reconstruct path
            - Finds path and creates array with shortest path
        7) Print information
        8) Return values for later computations
            - Not required, but used for testing
        9) Time function execution time
    
    Return:
        distance_dijkstra: Dictionary with distances for each node/destination 



## Path-Vector Routing
 Path Vector Routing
    
    Parameters:
        nodes: Total number of nodes in the network
        edges: Array with known [source][destination][distance] values
        source_node: Starting node for displaying distances
        
    Processes:
        1) Initialize distance dictionary
            - If Destination = Current Node -> Distance = 0
            - Else Distance = infinity
        2) Initialize paths dictionary
            - Create an empty array for node/destination
            - For n nodes, there will be n * n empty paths
        3) Create a dictionary for neighbors and fill with known distances
        4) Create a dictionary for distances and fill with infinity
            - If node is source node, set to 0
        5) Create an empty dictionary for paths
        6) Loop until updated = False
            - Loop through each source/destination
            - Check if path to destination includes source
                - Update if shorter path found
        7) Print information
        8) Time function execution time
    
    Return:
        distances: Dictionary with distances for each node/destination pair
        paths: Dictionary with paths for each node/destination pair