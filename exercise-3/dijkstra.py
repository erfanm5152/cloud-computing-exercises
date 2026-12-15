import heapq


intermediate_results = []
start_node = ""

def mapper(node_information):
    node = node_information[0]
    for neighbor , edge in node_information[1]["AdjacencyList"].items():
        intermediate_results.append((node + " " + neighbor , edge))
        print((node + " " + neighbor , edge))


def reducer(mapper_results, start_node):
    adjacency_matrix = {}
    for intermediate_result in mapper_results:
        start_edge , end_edge = intermediate_result[0].split(' ')
        if  not start_edge in adjacency_matrix.keys():
            adjacency_matrix[start_edge] = {}
        adjacency_matrix[start_edge][end_edge] = intermediate_result[1]
    return dijkstra(adjacency_matrix,start_node)


def dijkstra(graph, start):

    distances = {node: float('infinity') for node in graph}
    distances[start] = 0


    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances



if __name__ == "__main__":
    graph = {
        "A": {"Distance": 0, "AdjacencyList": {"B": 10, "C": 5}},
        "B": {"Distance": float('inf'), "AdjacencyList": {"C": 2, "D": 1}},
        "C": {"Distance": float('inf'), "AdjacencyList": {"E": 2, "B": 3, "D": 9}},
        "D": {"Distance": float('inf'), "AdjacencyList": {"E": 4}},
        "E": {"Distance": float('inf'), "AdjacencyList": {"A": 7, "D": 6}}
    }
    print("Mapper:")
    for node in graph.items():
        mapper(node)
    print("\n\nReducer:")
    print(reducer(intermediate_results,"A"))