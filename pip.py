from heapq import *

def h(s, g):
    return min(abs(s[0]-g), abs(s[1]-g))

def astar(a, b, goal):
    pq = [(h((0,0), goal), (0,0), [])]
    visited = set()

    while pq:
        _, (x, y), path = heappop(pq)

        if (x, y) in visited:
            continue
        visited.add((x, y))
        path = path + [(x, y)]

        if x == goal or y == goal:
            print("Solution Path:")
            for i in path:
                print(i)
            return

        moves = [
            (a, y), (x, b), (0, y), (x, 0),
            (x-min(x, b-y), y+min(x, b-y)),
            (x+min(y, a-x), y-min(y, a-x))
        ]

        for m in moves:
            if m not in visited:
                heappush(pq, (len(path)+h(m, goal), m, path))

a = int(input("Jug A: "))
b = int(input("Jug B: "))
goal = int(input("Goal: "))

astar(a, b, goal)