import networkx as nx

# Create a directed graph
G = nx.DiGraph()

# Add connections between people
G.add_edges_from([
    ("Amit", "Riya"),
    ("Amit", "Neha"),
    ("Riya", "Neha"),
    ("Neha", "Amit"),
    ("Rahul", "Neha"),
    ("Rahul", "Riya")
])

# Calculate PageRank
rank = nx.pagerank(G)

# Display influence scores
for person, score in sorted(
    rank.items(),
    key=lambda x: x[1],
    reverse=True
):
    print(person, round(score, 4))