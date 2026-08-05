from collections import deque
def valid(m_left,c_left):
    m_right=3-m_left
    c_right=3-c_left
    if m_left<0 or c_left<0 or m_left>3 or c_left>3:
        return False
    if(m_left>0 and c_left>m_left):
        return False
    if(m_right>0 and c_right>m_right):
        return False
    return True
def bfs():
    start=(3,3,0)
    goal=(0,0,1)
    queue=deque()
    queue.append((start,[start]))
    visited=set()
    moves=[(1,0),(2,0),(0,1),(0,2),(1,1)]
    while queue:
        state,path=queue.popleft()
        if state==goal:
            return path
        if state in visited:
            continue
        visited.add(state)
        m,c,boat=state
        for dm,dc in moves:
            if boat==0:
                new_state=(m-dm,c-dc,1)
            else:
                new_state=(m+dm,c+dc,0)
            if valid(new_state[0],new_state[1]) and new_state not in visited:
                queue.append((new_state,path+[new_state]))
solution=bfs()
print("Solution Path:")
for step in solution:
    side="Left" if step[2]==0 else "Right"
    print(f"Missionaries left:{step[0]},cannibals left:{step[1]},boat:{side}")