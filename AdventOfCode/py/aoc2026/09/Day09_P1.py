file = open("../../input.txt")

lines = file.readlines()

board = []

for _line in lines:
    line = _line.replace("\n", "")
    board.append(line)

# Primera pasada simple

has_changed = True

while has_changed:
    has_changed = False

    new_board = []
    for y in range(0, len(board)):
        new_line = ""
        for x in range(0, len(board[y])):
            curr = board[y][x]
            print(curr, end="")

            if curr != ".": # Saltamos esto
                new_line += curr
                continue

            top = board[y-1][x] if y > 0 else None
            left = board[y][x-1] if x > 0 else None
            right = board[y][x+1] if x + 1 < len(board[y]) else None
            bottom = board[y+1][x] if y + 1 < len(board) else None

            # CORNERS
            # F
            if (top is None or top == "#" or top == "J" or top == "L" or top == "-") and \
                (left is None or left == "#" or left == "J" or left == "7" or left == "|") and \
                (right == "." or right == "-" or right == "7" or right == "J") and \
                (bottom == "." or bottom == "|" or bottom == "L" or bottom == "J"):
                curr = "F"

            # Dos compatibles
            if (right == "-" or right == "7" or right == "J") and \
                (bottom == "|" or bottom == "J" or bottom == "L"):
                curr = "F"

            # 7
            if (top is None or top == "#" or top == "J" or top == "L" or top == "-") and \
                (left == "." or left == "F" or left == "-" or left == "L") and \
                (right is None or right == "#" or right == "L" or right == "F" or right == "|") and \
                (bottom == "." or bottom == "|" or bottom == "L" or bottom == "J"):
                curr = "7"

            if (left == "-" or left == "F" or left == "L") and \
                (bottom == "|" or bottom == "J" or bottom == "L"):
                curr = "7"

            # J
            if (top == "." or top == "F" or top == "|" or top == "7") and \
                (left == "." or left == "F" or left == "-" or left == "L") and \
                (right is None or right == "#" or right == "L" or right == "F" or right == "|") and \
                (bottom is None or bottom == "#" or bottom == "F" or bottom == "7" or bottom == "-"):
                curr = "J"

            if (top == "|" or top == "F" or top == "7") and \
                (left == "-" or left == "F" or left == "L"):
                curr = "J"

            # L
            if (top == "." or top == "F" or top == "|" or top == "7") and \
                (left is None or left == "#" or left == "7" or left == "J" or left == "|") and \
                (right == "." or right == "-" or right == "7" or right == "J") and \
                (bottom is None or bottom == "#" or bottom == "F" or bottom == "7" or bottom == "-"):
                curr = "L"

            if (top == "|" or top == "F" or top == "7") and \
                (right == "-" or right == "7" or right == "J"):
                curr = "L"

            # CONNECTORS: | -
            # -
            if (top is None or top == "#" or top == "J" or top == "-" or top == "L") and \
                (left == "." or left == "F" or left == "-" or left == "L") and \
                (right == "." or right == "-" or right == "7" or right == "J") and \
                (bottom is None or bottom == "#" or bottom == "F" or bottom == "-" or bottom == "7"):
                curr = "-"

            if (left == "F" or left == "-" or left == "L") and \
                (right == "-" or right == "7" or right == "J"):
                curr = "-"

            if (top is None or top == "-" or top == "J" or top == "L" or top == "#") and \
                (bottom is None or bottom == "-" or bottom == "F" or bottom == "7" or bottom == "#"):
                curr = "-"

            # |
            if (top == "." or top == "F" or top == "|" or top == "7") and \
                (left is None or left == "#" or left == "7" or left == "J") and \
                (right is None or right == "#" or right == "F" or right == "L") and \
                (bottom == "." or bottom == "|" or bottom == "J" or bottom == "L"):
                curr = "|"

            if (top == "|" or top == "7" or top == "F") and \
                (bottom == "|" or bottom == "J" or bottom == "L"):
                curr = "|"

            if (left is None or left == "|" or left == "J" or left == "7" or left == "#") and \
                (right is None or right == "|" or right == "F" or right == "L" or right == "#"):
                curr = "|"

            # Cleanup and next turn
            new_line += curr
            if curr != board[y][x]:
                has_changed = True
                # print(y, x, curr, board[y][x])

        print()
        new_board.append(new_line)
    board = new_board

# Printing for debugging purpose
print("New board")

for y in range(0, len(board)):
    for x in range(0, len(board[y])):
        curr = board[y][x]
        print(curr, end="")
    print()

# Scoring system:

# | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print. 

score = 0

# However, these are only the base print times; to find the actual print time of a tile, 
# you need to multiply the base print time by the tile's position factor. 
# The position factor starts at 1; 
# it goes up by 1 for each tile between this tile and the top edge of the board, 
# and it goes up by 1000 for each tile between this tile and the left edge of the board.

for y in range(0, len(board)):
    for x in range(0, len(board[y])):
        curr = board[y][x]
        curr_score = 0

        if curr == "|":
            curr_score = 2
        elif curr == "-":
            curr_score = 3
        elif curr == "F":
            curr_score = 5
        elif curr == "7":
            curr_score = 7
        elif curr == "L":
            curr_score = 11
        elif curr == "J":
            curr_score = 13

        position_factor = 1 + y + (1000 * x)

        score += (curr_score * position_factor)

print("Board score:", score)
