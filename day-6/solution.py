from funclib import *

lines = inputs()
adj = {}
for l in lines:
    nodes = l.split("-")
    node, connected = nodes[0], nodes[1].split(",")

    if adj.get(node) is None:
        adj[node] = set(connected)
    else:
        adj[node] |= set(connected)

    for c in connected:
        if adj.get(c) is None:
            adj[c] = {node}
        else:
            adj[c] |= {node}


print(adj["2026"])
corners = [node for node, connected in adj.items() if len(connected) == 2]

print("corners:" ,corners)

queue = deque(corners)
visited = set(corners)

while queue:
    center = queue[0]
    for i in range(len(queue)):
        curr = queue.popleft()
        for neighbor in adj[curr]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

print(center)
