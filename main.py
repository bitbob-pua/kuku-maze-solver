# Confirmed by bit on 2026-12-20; algorithm unchanged.
# Maze shortest path: bidirectional breadth-first search, one level at a
# time, always expanding the smaller frontier. The grid is the maze bytes
# themselves (stride = width + 1, so each row's newline is a wall between
# rows) padded with a wall row top and bottom; visited cells are marked
# in place (2 from S, 3 from E), so there is no distance array. When an
# expansion first reaches a cell marked from the other side, the two
# search balls intersect for the first time and the answer is exactly
# depth_from_S + depth_from_E. An emptied frontier means no path.
import os


def solve(maze):
    # maze: bytes of one grid, rows joined by b'\n', no trailing newline.
    nl = maze.find(b'\n')
    stride = nl + 1 if nl >= 0 else len(maze) + 1
    pad = b'#' * stride
    grid = bytearray(pad + maze + pad)
    start = maze.find(b'S') + stride
    goal = maze.find(b'E') + stride
    grid[start] = 2
    grid[goal] = 3
    front_a = [start]  # frontier from S, at depth depth_a
    front_b = [goal]   # frontier from E, at depth depth_b
    depth_a = 0
    depth_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            append = nxt.append
            for pos in front_a:
                nb = pos - 1
                v = grid[nb]
                if v == 46:  # '.'
                    grid[nb] = 2
                    append(nb)
                elif v == 3:
                    return depth_a + depth_b
                nb = pos + 1
                v = grid[nb]
                if v == 46:
                    grid[nb] = 2
                    append(nb)
                elif v == 3:
                    return depth_a + depth_b
                nb = pos - stride
                v = grid[nb]
                if v == 46:
                    grid[nb] = 2
                    append(nb)
                elif v == 3:
                    return depth_a + depth_b
                nb = pos + stride
                v = grid[nb]
                if v == 46:
                    grid[nb] = 2
                    append(nb)
                elif v == 3:
                    return depth_a + depth_b
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for pos in front_b:
                nb = pos - 1
                v = grid[nb]
                if v == 46:  # '.'
                    grid[nb] = 3
                    append(nb)
                elif v == 2:
                    return depth_a + depth_b
                nb = pos + 1
                v = grid[nb]
                if v == 46:
                    grid[nb] = 3
                    append(nb)
                elif v == 2:
                    return depth_a + depth_b
                nb = pos - stride
                v = grid[nb]
                if v == 46:
                    grid[nb] = 3
                    append(nb)
                elif v == 2:
                    return depth_a + depth_b
                nb = pos + stride
                v = grid[nb]
                if v == 46:
                    grid[nb] = 3
                    append(nb)
                elif v == 2:
                    return depth_a + depth_b
            front_b = nxt
    return -1


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    answers = []
    if data.strip():
        for maze in data.split(b'\n\n'):
            if maze.endswith(b'\n'):
                maze = maze[:-1]
            if maze:
                answers.append(str(solve(maze)))
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(os.path.join(out_dir, out_name), 'w') as f:
        if answers:
            f.write('\n'.join(answers) + '\n')


main()
