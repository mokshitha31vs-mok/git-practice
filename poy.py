from collections import deque

# Check if a state is valid
def is_valid(m_left, c_left):
    m_right = 3 - m_left
    c_right = 3 - c_left

    if m_left < 0 or c_left < 0 or m_left > 3 or c_left > 3:
        return False

    if (m_left > 0 and c_left > m_left):
        return False

    if (m_right > 0 and c_right > m_right):
        return False

    return True

# BFS Algorithm
def bfs():
    start = (3, 3, 'L')
    goal = (0, 0, 'R')

    queue = deque()
    queue.append((start, [start]))

    visited = set()
    visited.add(start)

    moves = [(2,0), (0,2), (1,1), (1,0), (0,1)]

    while queue:
        (m, c, boat), path = queue.popleft()

        if (m, c, boat) == goal:
            return path

        for dm, dc in moves:
            if boat == 'L':
                new_state = (m-dm, c-dc, 'R')
            else:
                new_state = (m+dm, c+dc, 'L')

            nm, nc, nb = new_state

            if is_valid(nm, nc) and new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))

    return None

# Print Solution
solution = bfs()

if solution:
    print("Solution Path:")
    for state in solution:
        print(state)
else:
    print("No solution found.")