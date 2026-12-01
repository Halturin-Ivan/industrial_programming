n, m = map(int, input().split())
maze = ["".join(input().split()) for _ in range(n)]

stack = [(0, 0)]
visited = set()
pdf_count = 0
exit_found = False
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while stack:
    row, col = stack.pop()

    if (row, col) in visited or maze[row][col] == "1":
        continue
    visited.add((row, col))

    if maze[row][col] == "E":
        exit_found = True
        continue


    if maze[row][col] == "P":
        pdf_count += 1

    for dr, dc in directions:
        next_row = row + dr
        next_col = col + dc

        if 0 <= next_row < n and 0 <= next_col < m:
            stack.append((next_row, next_col))

print(pdf_count if exit_found else -1)
