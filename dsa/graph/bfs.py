from collections import deque  # noqa: I001

def bfs(root):
    queue = deque([root])
    visited = set([root])  # noqa: C405
    while queue:
        node = queue.popleft()
        print(node.value)  # Process the node (e.g., print its value)
        for neighbor in node.neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)  
