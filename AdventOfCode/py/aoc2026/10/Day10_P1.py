file = open("../../input.txt")

input = file.read()

regions = input.split("\n\n")

def process_board(board: list) -> int: 
    """
    Acepta un 'tablero' (robot + shelter) y devuelve el número mínimo de instrucciones
    """
    # Locate robot:
    starting_pos = ()
    for y in range(0, len(board)):
        for x in range(0, len(board[y])):
            if board[y][x] == "@":
                starting_pos = (x, y)

    calculating = True
    positions = [starting_pos] 
    cache = set([f"{x},{y}"])
    steps = 0
    while calculating:
        new_positions = []
        for (_x, _y) in positions: # dijistra
            top = (_x, _y - 1)
            right = (_x + 1, _y)
            bottom = (_x, _y + 1)
            left = (_x - 1, _y)

            def is_valid_pos(_position):
                (_pos_x, _pos_y) = _position
                if _pos_x < 0 or _pos_y < 0: return False
                if _pos_x >= len(board[0]) or _pos_y >= len(board): return False
                if board[_pos_y][_pos_x] == "#": return False
                if f"{_pos_x},{_pos_y}" in cache: return False
                return True

            _positions = [top, right, bottom, left]
            for _pos in _positions:
                if is_valid_pos(_pos) == True:
                    if board[_pos[1]][_pos[0]] == "S":
                        calculating = False
                        cache.add(f"{_pos[0]},{_pos[1]}")
                    else:
                        cache.add(f"{_pos[0]},{_pos[1]}")
                        new_positions.append(_pos)

        positions = new_positions
        steps += 1

    return steps

total_score = 1

for region in regions:
    # Identify sections:
    lines = region.split("\n")
    separators = [0]
    for i in range(1, len(lines[0]) - 1): # First and last columns do not count, they are #
        is_separator = True
        for line in lines:
            if line[i] != "#":
                is_separator = False
        if is_separator is True:
            separators.append(i)
    sections = [[] for item in separators] 
    separators.append(len(lines[0])-1) # Añadimos el último caracter por simplicidad
    
    # Okey, tenemos identificadas las secciones:
    for line in lines: # identify and separate sections
        for j in range(0, len(separators) - 1): # index of separators
            segment = line[separators[j]:separators[j+1]]
            sections[j].append(segment)

    region_score = 0
    for board in sections:
        board_score = process_board(board)
        region_score += board_score
    
    total_score *= region_score

print("Final score:", total_score)