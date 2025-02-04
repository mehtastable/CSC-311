#!/usr/bin/env python
# coding: utf-8

### import packages
"""
Packages Imported
os:                 Python system functions
itertools:          Multiple loop variables
time:               Python time functions
pandas:             Create and use tabular data frames
heapq:              Priority queue algorithm
NetworkX:           Graph network
Matplotlib:         Plot graphs
%matplotlib inline: Display plots within Jupyter Notebook cells
"""
import os
import itertools
import time as time
import pandas as pd
import heapq
import networkx as nx
import matplotlib.pyplot as plt



### user defined functions

### open file function
def OpenFile(file_path):
    """
    OpenFile Function
    
    Parameters:
        file_path: Path to file to open
        
    Processes:
        1) Prompt user for file name
            - If error, display error then prompt again
            - Continue loop until file found
        2) Return file header and data in file
    
    Return:
        data_header: Pandas header of the data
        data_df: Pandas dataframe of data
    """
    
    
    ### open file
    while True:
        ### prompt user for file if file_path not given
        if file_path == "":
            file_path = input("Please enter the file name: ")
        
        ### file found
        if os.path.isfile(file_path):
            ### open file
            try:
                print(f"Opening file: {file_path}")
                print(f"Reading file: {file_path}")
                data_header = int(pd.read_csv(file_path, nrows = 0, dtype=int).columns.values[0])
                data_df = pd.read_csv(file_path, delimiter = " ", skiprows = 1, 
                                         names = {"Node 1":int, "Node 2":int, "Distance":float})
                print(f"File Opened\n")
                break
            ### print exception
            except Exception as e:
                print(f"Error reading the file: {e}")
        ### file not found
        else:
            print("File not found. Please try again.")

    ### return variables
    return data_header, data_df



### initialize data
def InitializeData(data_header, data_df):
    """
    InitializeData Function
    
    Parameters:
        data_header: header from data file
        data_df: data in a pandas dataframe
        
    Processes:
        1) Redefine variables if needed
            - data_header is the number of nodes in the network
            - data_df contains the network
                - [node 1, node 2, distance]
        2) Create edges array
            - Convert network to array
            - Easier to iterate through
        3) Create neighbors dictionary
            - Stores the distances to known neighbor pairs
    
    Return:
        network: Changed variable
        nodes: Changed variable
        edges: Array of [node 1, node 2, distance]
        neighbors: Dictionary of known neighbors and distances
    """
    ### header of file is number of nodes in network
    nodes = data_header
    
    ### renaming pandas dataframe for easier use
    network = data_df
    
    ### creating the edge list with nodes and distances
    edges = [[node1, node2, distance] for (node1, node2, distance) in zip(network["Node 1"], network["Node 2"], network["Distance"])]

    # ### initialize neighbors and distance
    # neighbors = {i: {} for i in range(nodes)}
    # for (node1, node2, distance) in edges:
    #     neighbors[node1][node2] = distance
    #     neighbors[node2][node1] = distance
        
    ### print initilized data
    print(f"Number of nodes in the network: {nodes}\n")
    print(f"Network Nodes and Distances:\n{network}\n")
    
    ### return each variable
    return network, nodes, edges, # neighbors



### networkx network graph function
def NetworkXGraph(network):
    """
    NetworkX Graph
    
    Parameters:
        network: pandas dataframe with [node 1, node 2, distance]
        
    Processes:
        1) Create graph object
        2) Add all edges of the network to graph
        3) Create edgelist from graph data
        4) Initialize graph position
            - circular, spiral, spring, etc.
        5) Draw the network
            - Draw nodes: Nodes of the network
            - Draw edges: Paths (edges) of the network
            - Draw labels: Node labels
            - Draw edge labels: Path (edge) labels
        6) Plot using matplotlib
    
    Return:
        graph: data for the graph
    """
    ### create graph
    graph = nx.Graph()

    ### add edge
    for i in range(network.shape[0]):
        graph.add_edge(network["Node 1"][i], network["Node 2"][i], weight=network["Distance"][i])

    ### create edgelist
    edgelist = [[node1, node2] for (node1, node2, distance) in graph.edges(data=True)]

    ### position for all nodes
    graph_position = nx.circular_layout(graph)

    ### draw nodes, edges, labels, and edge labels
    nx.draw_networkx_nodes(graph, graph_position, node_size=500)
    nx.draw_networkx_edges(graph, graph_position, edgelist, width=3)
    nx.draw_networkx_labels(graph, graph_position, font_size=20)
    edge_labels = nx.get_edge_attributes(graph, "weight")
    nx.draw_networkx_edge_labels(graph, graph_position, edge_labels, label_pos=0.4)

    ### show plot
    plt.title("Sample Network Graph")
    plt.show()

    return graph, edgelist



### distance vector routing function
def DistanceVectorRouting(nodes, edges, source_node):
    """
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
    """
    ### start timer
    start_time = time.perf_counter()
    
    ### initialize distance vector, paths, and neighbors
    distance_vector = {source: {destination: 0 if source == destination
                                else float('inf') for destination in range(nodes)}
                       for source in range(nodes)}
    
    paths = {source: {destination: [] for destination in range(nodes)} 
             for source in range(nodes)}

    neighbors = {source: {} for source in range(nodes)}
    for (source, destination, distance) in edges:
        neighbors[source][destination] = distance
        neighbors[destination][source] = distance
    
    ### send vector function
    updated = True
    
    ### loop until distances/paths aren't updated
    while updated:
        updated = False
        
        ### for each node, update the distance vector based on neighbors
        for (source, destination) in itertools.product(range(nodes), range(nodes)):
            for neighbor in neighbors[source]:
                
                ### Bellman-Ford equation
                if neighbors[source][neighbor] + distance_vector[neighbor][destination] < distance_vector[source][destination]:
                    distance_vector[source][destination] = neighbors[source][neighbor] + distance_vector[neighbor][destination]
                    paths[source][destination] = [source] + paths[neighbor][destination]
                    
                    ### added condition to include final node in path
                    if [neighbor] == [destination]:
                        paths[source][destination] += [destination]
                    
                    ### updated => continue loop
                    updated = True
    
    ### end timer
    elapsed_time = time.perf_counter() - start_time
    
    ### print information
    print("Distance Vector Routing")
    print(f"Starting with Node {source_node}")
    for destination_node in range(nodes):
        
        if destination_node == source_node:
            print(f"{destination_node}: This is the starting node")
        
        else:
            distance = distance_vector[source_node][destination_node]
            path = paths[source_node][destination_node]
            
            if path:
                path_str = ' -> '.join(map(str, path))
                print(f"{destination_node}: Shortest distance from node {source_node} to {destination_node} is {distance} with path {path_str}")
            
            else:
                print(f"{destination_node}: No path from node {source_node} to node {destination_node}")

    print(f"Time Elapsed: {elapsed_time:.6f} seconds\n\n\n")

    ### stores values if needed later
    return distance_vector, paths



def DijkstrasAlgorithm(nodes, edges, source_node):
    """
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
        distance_dijkstra: Dictionary with distances for each node/destination pair
        paths: Dictionary with paths for each node/destination pair
    """
    ### start timer
    start_time = time.perf_counter()

    ### create adjacency matrix
    graph = {i: [] for i in range(nodes)}
    for node1, node2, weight in edges:
        graph[node1].append((node2, weight))
        graph[node2].append((node1, weight))
    
    ### dictionary for shortest distances
    distances_dijkstra = {i: float('inf') for i in range(nodes)}
    distances_dijkstra[source_node] = 0
    
    ### initiate priority queue to store nodes with distance
    priority_queue = [(0, source_node)]
    
    ### dictionary for shortest path tree
    previous_nodes = {i: None for i in range(nodes)}
    
    ### continue through entire queue
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        ### skip if current distance > stored distance
        if current_distance > distances_dijkstra[current_node]:
            continue
        
        ### check neighbors
        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            
            ### update if shorter path found
            if distance < distances_dijkstra[neighbor]:
                distances_dijkstra[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))
    
    ### function to reconstruct path
    def paths(destination_node):
        path = []
        while destination_node is not None:
            path.insert(0, destination_node)
            destination_node = previous_nodes[destination_node]
        return path

    ### end timer
    elapsed_time = time.perf_counter() - start_time

    ### print information
    print(f"Dijkstra's Algorithm Routing")
    print(f"Starting with Node {source_node}")
    for destination_node in range(nodes):
        if destination_node == source_node:
            print(f"{destination_node}: This is the starting node")
        
        else:
            distance = distance_vector[source_node][destination_node]
            path = paths(destination_node)
            
            if path:
                path_str = ' -> '.join(map(str, path))
                print(f"{destination_node}: Shortest distance from node {source_node} to {destination_node} is {distance} with path {path_str}")
            
            else:
                print(f"{destination_node}: No path from node {source_node} to node {destination_node}")

    ### print elapsed time
    print(f"Time Elapsed: {elapsed_time:.6f} seconds\n\n\n")
    
    return distances_dijkstra, paths



### path vector routing function
def PathVectorRouting(nodes, edges, source_node):
    """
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
    """
    ### start timer
    start_time = time.perf_counter()
    
    ### initialize distances, paths, and neighbors
    neighbors = {source: {} for source in range(nodes)}
    for (source, destination, distance) in edges:
        neighbors[source][destination] = distance
        neighbors[destination][source] = distance

    distances = {source: {destination: 0 if source == destination
                       else float('inf') for destination in range(nodes)}
                for source in range(nodes)}
    paths = {source: {destination: [source] if source == destination else [] for destination in range(nodes)} 
             for source in range(nodes)}
    
    ### send vector function
    updated = True
    
    ### loop until distances/paths aren't updated
    while updated:
        updated = False
        
        ### for each source/destination, update the distance/paths based on neighbors
        for (source, destination) in itertools.product(range(nodes), range(nodes)):
            for neighbor in neighbors[source]:

                ### check if neighbor path to destination includes source
                if source not in paths[neighbor][destination]:
                    new_distance = neighbors[source][neighbor] + distances[neighbor][destination]

                    ### update distance and path if better than previous
                    if new_distance < distances[source][destination]:
                        distances[source][destination] = new_distance
                        paths[source][destination] = [source] + paths[neighbor][destination]

                        ### updated -> continue loop
                        updated = True
                
    ### end timer
    elapsed_time = time.perf_counter() - start_time
    
    ### print information
    print("Path Vector Routing")
    print(f"Starting with Node {source_node}")
    for destination_node in range(nodes):
        
        if destination_node == source_node:
            print(f"{destination_node}: This is the starting node")
        
        elif destination_node != source_node:
            distance = distances[source_node][destination_node]
            path = paths[source_node][destination_node]
            
            if path:
                path_str = ' -> '.join(map(str, path))
                print(f"{destination_node}: Shortest distance from node {source_node} to {destination_node} is {distance} with path {path_str}")
            
            else:
                print(f"{destination_node}: No path from node {source_node} to node {destination_node}")

    print(f"Time Elapsed: {elapsed_time:.6f} seconds\n\n\n")

    ### stores values if needed later
    return distances, paths



### Main Program

### program title
print("Distance Between Nodes Program\n")

### file path
file_path = "network.dat"

### open file
data_header_df, data_df = OpenFile(file_path)

### initialize data
network, nodes, edges = InitializeData(data_header_df, data_df)

### plot network using NetworkX
network_graph, edgelist = NetworkXGraph(network)

### starting node
source_node = 0

### call distance function
distance_vector, paths_distance_vector = DistanceVectorRouting(nodes, edges, source_node)
distances_dijkstras, paths_dijkstras = DijkstrasAlgorithm(nodes, edges, source_node)
distance_paths, paths_paths = PathVectorRouting(nodes, edges, source_node)

