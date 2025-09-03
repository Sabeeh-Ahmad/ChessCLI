# -----
# Board
# -----
board = [0] * 8

for i in range(len(board)):
  board[i] = ["  "] * 8

# [8 x 8]
# (0, 0) -> a8
def print_board(board):
  for i, row in enumerate(board):
    print(8 - i, end=": ")
    for j, col in enumerate(row):
      print(col, end=" ")
    print("\n")
  print(" " * 3 + "a" + " " * 2 + "b" + " " * 2 + "c" + " " * 2 + "d" + " " * 2 + "e" + " " * 2 + "f" + " " * 2 + "g" + " " * 2 + "h" + " " * 2)


# ------
# Peices
# ------

# white Peices
wP_map = {
  "wP": [(6, 0), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5), (6, 6), (6, 7)], # white Pawn
  "wN": [(7, 1), (7, 6)], # white Knight. yes, N = Knight
  "wB": [(7, 2), (7, 5)], # white Bishop
  "wR": [(7, 0), (7, 7)], # white Rook
  "wQ": [(7, 3)], # white Queen
  "wK": [(7, 4)] # white King
}

# black Peices
bP_map = {
  "bP": [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7)], # black Pawn
  "bN": [(0, 1), (0, 6)], # black Knight. yes, N = Knight
  "bB": [(0, 2), (0, 5)], # black Bishop
  "bR": [(0, 0), (0, 7)], # black Rook
  "bQ": [(0, 3)], # black Queen
  "bK": [(0, 4)] # black King
}

# column map
col_map = {
  "a": 0,
  "b": 1,
  "c": 2,
  "d": 3,
  "e": 4,
  "f": 5,
  "g": 6,
  "h": 7
}

def put_peices(board):
  # White Peices
  for peice, squares in wP_map.items():
    for square in squares:
      x, y = square[0], square[1]
      board[x][y] = peice

  # Black Peices
  for peice, squares in bP_map.items():
    for square in squares:
      x, y = square[0], square[1]
      board[x][y] = peice

put_peices(board)

# -----
# Turns
# -----

curr_turn = 1
while True:
  try:
    print_board(board)
    print("")

    curr_player = ""
    if curr_turn % 2 == 1:
      curr_player = "white"
    else:
      curr_player = "black"

    curr_turn += 1
    print(curr_player, "to move!", end="\n")

    # -----------------------
    # Move peice on each turn
    # -----------------------

    starting_square = input("Enter the square whose peice you'd like to play: ")
    startx, starty = starting_square[0], starting_square[1]
    startx = col_map[startx]
    starty = 8 - int(starty)
    startx, starty = starty, startx

    ending_square = input("Enter the square you'd like to move your peice to: ")
    print("\n")
    endx, endy = ending_square[0], ending_square[1]
    endx = col_map[endx]
    endy = 8 - int(endy)
    endx, endy = endy, endx

    temp = board[startx][starty]
    board[startx][starty] = "  "
    board[endx][endy] = temp