def dfs(node, visited):
    if node not in visited:
        visited.add(node)
        print(node.value)  # Process the node (e.g., print its value)
        for neighbor in node.neighbors:
            dfs(neighbor, visited)

    