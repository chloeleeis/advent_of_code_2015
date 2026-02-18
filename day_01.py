def final_floor(instructions: str) -> int:
    floor = 0
    for char in instructions:
        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1
    return floor

def first_basement(instructions: str) -> int:
    floor = 0
    for i, char in enumerate(instructions, start=1):
        if char == '(':
            floor += 1
        elif char == ')':
            floor -= 1
        if floor == -1:
            return i
    return -1

if __name__ == '__main__':
    with open('input/day_01', 'r') as file_object:
        input_text = file_object.read().strip()

    result1 = final_floor(input_text)
    print('Santa ends up on floor:', result1)

    result2 = first_basement(input_text)
    print('First position entering basement:', result2)
