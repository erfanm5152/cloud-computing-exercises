


def mapper(page,page_data):
    page_rank = page_data["PageRank"]
    neighbors = page_data["AdjacencyList"]
    output = {}
    if neighbors:
        contribution = page_rank / len(neighbors)
        for neighbor in neighbors:
            output[neighbor] = contribution

    # output[page] = page_data
    print('\t\t'+str(output))
    return output


def reducer(mapper_results , alpha=0.5,num_pages=1):
    new_ranks = {}
    for page , contributions in mapper_results.items():
        new_rank = alpha / num_pages
        for contribution in contributions.values():
            new_rank += (1-alpha)*contribution

        new_ranks[page] = new_rank

    return new_ranks



if __name__ =="__main__":
    graph = {
        "A": {"PageRank": 1.0, "AdjacencyList": ["B", "C"]},
        "B": {"PageRank": 0.5, "AdjacencyList": ["A"]},
        "C": {"PageRank": 0.5, "AdjacencyList": []}
    }

    new_ranks={}

    print(graph)

    iteration = 1
    eps = 0.0001
    converged = False
    while not converged:
        print(f"\niteration: {iteration}")
        print("\n\tMapper:")
        for page,page_data in graph.items():
            mapped_values = mapper(page,page_data)
            for key, value in mapped_values.items():
                if key not in new_ranks:
                    new_ranks[key] = {}
                new_ranks[key][page] = value

        print("\n\tReducer:")

        updated_ranks = reducer(new_ranks, num_pages=len(graph))
        converged = True

        for page, new_rank in updated_ranks.items():
            if abs(new_rank - graph[page]['PageRank'])>eps:
                converged = False
            graph[page]["PageRank"] = new_rank
        for page, page_data in graph.items():
            print(f"\t\tPage: {page}, PageRank: {page_data['PageRank']}")
        iteration +=1

