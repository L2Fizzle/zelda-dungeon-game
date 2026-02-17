'''

This program:
    - Prompts the user for moves and updates Link's position accordingly.
    - Continues the game until Link reaches the exit.
Author: Faisal Hasen
When: March 27, 2025

'''
POSSIBLE_MOVES = ["up","down","left","right"]

def read_dungeon(filename):
    with open(filename, 'r') as file:
        dungeon_grid = []
        for line in file:
            dungeon_row = []
            line = line.strip()

            for character in line:
                dungeon_row.append(character)
            dungeon_grid.append(dungeon_row)

        return dungeon_grid

def display_dungeon(dungeon):

    emoji_dungeon = []

    for row in dungeon:
        emoji_row = []
        for item in row:
            item = get_emoji(item)
            emoji_row.append(item)
        emoji_dungeon.append(emoji_row)


    for row in emoji_dungeon:
        print(" ".join(row))

def find_link(dungeon):

    for row_index in range(len(dungeon)):
        for column_index in range(len(dungeon[0])):
            if dungeon[row_index][column_index] == "L":
                return (row_index,column_index)
    return None

def get_emoji(char):
    if char == "L":
        emoji = '🧝'
    elif char == '#':
        emoji = '🗿'
    elif char == '*':
        emoji = '🌿'
    elif char == 'E':
        emoji = '🚪'
    return emoji

def find_exit(dungeon):

    exit_location = ()
    location_found = False

    for row_index in range(len(dungeon)):
        for column_index in range(len(dungeon[0])):
            if dungeon[row_index][column_index] == "E":
                exit_location += (row_index,column_index)
                location_found = True

    if location_found:
        return exit_location
    else:
        return None

def get_valid_moves(dungeon, pos):

    valid_moves = []
    valid_move_areas = ['*','E']
    num_rows = len(dungeon)
    num_cols = len((dungeon[0]))

    link_row, link_col = pos

    moves = [[1,0],[-1,0],[0,-1],[0,1]]

    for move in moves:
        new_row = link_row + move[0]
        new_col = link_col + move[1]

        if 0 <= new_row < num_rows and 0 <= new_col < num_cols:
            if dungeon[new_row][new_col] in valid_move_areas:
                valid_moves.append((new_row,new_col))

    return valid_moves

def get_move(valid_moves,pos):
    '''

    Prompts the user to input a valid move and converts it into a position tuple.

    parameters:
    valid_moves(list) - list of tuples, valid move positions.
    pos (tuple) - Link's current position.

    returns:
    converted_move (tuple) - (row, col) new position if valid.

    '''

    while True:
        move = input("Enter move (up, down, left, right): ").strip().lower()
        if move in POSSIBLE_MOVES:
            link_row, link_col = pos
            move_dict = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
            converted_move = (link_row + move_dict[move][0], link_col + move_dict[move][1])
            if converted_move in valid_moves:
                return converted_move
        print("Invalid move.", end=" ")

def move_link(dungeon,pos,converted_move):
    '''

    Updates Link's position in the dungeon.
    parameters:
    dungeon (list) - 2D list of the dungeon grid.
    pos (tuple) - current position of Link.
    converted_move (tuple) - new position of Link.

    '''
    link_row, link_col = pos
    move_row, move_col = converted_move
    dungeon[move_row][move_col] = "L"
    dungeon[link_row][link_col] = "*"


def main():
    filename = input("Enter filename: ")
    dungeon = read_dungeon(filename)
    display_dungeon(dungeon)
    pos = find_link(dungeon)

    exit_pos = find_exit(dungeon)
    valid_moves = get_valid_moves(dungeon,pos)

    while exit_pos != pos:
        converted_move = get_move(valid_moves,pos)
        move_link(dungeon,pos,converted_move)
        display_dungeon(dungeon)
        pos = find_link(dungeon)
        valid_moves = get_valid_moves(dungeon, pos)
    if exit_pos == pos:
        print("You have reached the exit!")

if __name__ == "__main__":
    main()