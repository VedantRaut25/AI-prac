from collections import defaultdict

graph = {
    'A': ['B','C'],
    'B': ['D','E'],
    'C': ['F'],
    'D': [], 'E': ['G'], 'F': [], 'G': []
}

def dls(node, goal, depth, visited=set()):
    if depth < 0: return False
    if node == goal: return True
    if depth == 0: return False
    for n in graph.get(node, []):
        if dls(n, goal, depth-1, visited):
            return True
    return False

def iddfs(start, goal, max_depth=10):
    for depth in range(max_depth+1):
        if dls(start, goal, depth):
            return True, depth
    return False, None

if __name__ == "__main__":
    found, depth = iddfs('A','G', max_depth=6)
    print("Found:", found, "at depth:", depth)
