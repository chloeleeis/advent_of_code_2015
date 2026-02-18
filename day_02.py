def wrapping_paper(dimensions: str) -> int:
    l, w, h = map(int, dimensions.split('x'))

    surface = 2*l*w + 2*w*h + 2*h*l
    more = min(l*w, w*h, h*l)
    return surface + more


def total_wrapping_paper(instructions):
    total = 0
    for line in instructions:
        total += wrapping_paper(line)
    return total


if __name__ == '__main__':
    with open('input/day_02', 'r') as f:
        instructions = f.read().strip().splitlines()

    result = total_wrapping_paper(instructions)
    print('Total wrapping paper needed:', result)




def ribbon(dimensions: str) -> int:
    l, w, h = map(int, dimensions.split('x'))

    sides = sorted([l, w, h])
    wrap = 2 * (sides[0] + sides[1])
    bow = l * w * h
    return wrap + bow


def total_ribbon(instructions):
    total = 0
    for line in instructions:
        total += ribbon(line)
    return total


if __name__ == '__main__':
    with open('input/day_02', 'r') as f:
        instructions = f.read().strip().splitlines()

    result = total_ribbon(instructions)
    print('Total ribbon needed:', result)