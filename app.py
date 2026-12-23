from collections import deque

def shortest_path(grid, start, goal):
    height, width = len(grid), len(grid[0])
    def open_cell(p):
        r, c = p
        return 0 <= r < height and 0 <= c < width and grid[r][c] == 0
    if not open_cell(start) or not open_cell(goal):
        raise ValueError("start and goal must be open")
    queue = deque([(start, [start])]); seen = {start}
    while queue:
        (r, c), path = queue.popleft()
        if (r, c) == goal: return path
        for nxt in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
            if open_cell(nxt) and nxt not in seen:
                seen.add(nxt); queue.append((nxt, path + [nxt]))
    return None
