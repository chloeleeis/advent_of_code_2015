def count_houses(instructions: str) -> int:
    x, y = 0, 0
    visited = {(x, y)}
    for r in instructions:
        if r == '^':
            y += 1
        elif r == 'v':
            y -= 1
        elif r == '>':
            x += 1
        elif r == '<':
            x -= 1
        visited.add((x, y))
    return len(visited)

if __name__ == '__main__':
    with open('input/day_03', 'r') as file_object:
        input_text = file_object.read().strip()

    result = count_houses(input_text)
    print('Number of houses that receive at least one present:', result)



def count_houses_with_robo(instructions: str) -> int:
    san_x, san_y = 0, 0
    ro_x, ro_y = 0, 0
    visited = {(0, 0)}

    for i, r in enumerate(instructions):
        if i % 2 == 0:
            if r == '^':
                san_y += 1
            elif r == 'v':
                san_y -= 1
            elif r == '>':
                san_x += 1
            elif r == '<':
                san_x -= 1
            visited.add((san_x, san_y))
        else:
            if r == '^':
                ro_y += 1
            elif r == 'v':
                ro_y -= 1
            elif r == '>':
                ro_x += 1
            elif r == '<':
                ro_x -= 1
            visited.add((ro_x, ro_y))

    return len(visited)

if __name__ == '__main__':
    with open('input/day_03', 'r') as file_object:
        input_text = file_object.read().strip()

    result = count_houses_with_robo(input_text)
    print('Number of houses that receive at least one present (Santa + Robo-Santa):', result)
