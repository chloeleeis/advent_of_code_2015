def apply_instructions(instructions):

    grid = [[0 for _ in range(1000)] for _ in range(1000)]

    for line in instructions:
        parts = line.split()
        if line.startswith('turn on'):
            x1, y1 = map(int, parts[2].split(','))
            x2, y2 = map(int, parts[4].split(','))
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    grid[x][y] = 1

        elif line.startswith('turn off'):
            x1, y1 = map(int, parts[2].split(','))
            x2, y2 = map(int, parts[4].split(','))
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    grid[x][y] = 0

        elif line.startswith('toggle'):
            x1, y1 = map(int, parts[1].split(','))
            x2, y2 = map(int, parts[3].split(','))
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    grid[x][y] = 1 - grid[x][y]

    count = 0
    for row in grid:
        count += sum(row)
    return count

if __name__ == '__main__':
    with open('input/day_06', 'r') as f:
        instructions = f.read().strip().splitlines()

    result = apply_instructions(instructions)
    print('Number of lights :', result)



def apply_instructions_brightness(instructions):

    grid = [[0 for _ in range(1000)] for _ in range(1000)]

    for line in instructions:
        parts = line.split()
        if line.startswith('turn on'):
            x1, y1 = map(int, parts[2].split(','))
            x2, y2 = map(int, parts[4].split(','))
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    grid[x][y] += 1

        elif line.startswith('turn off'):
            x1, y1 = map(int, parts[2].split(','))
            x2, y2 = map(int, parts[4].split(','))
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    grid[x][y] = max(0, grid[x][y] - 1)

        elif line.startswith('toggle'):
            x1, y1 = map(int, parts[1].split(','))
            x2, y2 = map(int, parts[3].split(','))
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    grid[x][y] += 2

    total_brightness = 0
    for row in grid:
        total_brightness += sum(row)
    return total_brightness


if __name__ == '__main__':
    with open('input/day_06', 'r') as f:
        instructions = f.read().strip().splitlines()

    result = apply_instructions_brightness(instructions)
    print('Total brightness of all lights:', result)