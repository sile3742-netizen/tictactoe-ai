import tkinter as tk

current_player = None   # will become "X" or "O"
buttons = []

def new_board() -> list:
   board = [
      [None, None, None],
      [None, None, None],
      [None, None, None],
   ] 
   return board

board = new_board()

# mutate board
def make_move(board, pos):
    board[pos[0]][pos[1]] = current_player
    buttons[pos[0]][pos[1]].config(text=current_player)

def get_winner(board):
    combos = [
        board[0], board[1], board[2],
        [board[0][0],board[1][0],board[2][0]],
        [board[0][1],board[1][1],board[2][1]],
        [board[0][2],board[1][2],board[2][2]],
        [board[0][0],board[1][1],board[2][2]],
        [board[2][0],board[1][1],board[0][2]]
    ]

    for combo in combos:
        if (combo[0] is not None) and combo[0] == combo[1] == combo[2]:
            return str(combo[0] + " wins")

def is_draw(board):
    if None not in board[0]:
        if None not in board[1]:
            if None not in board[2]:
                if get_winner(board) == None: print("Draw.")


def on_click(row, col):
    global current_player
    print(current_player, "clicked", row, col)
    make_move(board, (row,col))
    if get_winner(board): print(get_winner(board))
    is_draw(board)
    
    
   

    if current_player == "O":
        current_player = "X"
    else: current_player = "O"


    # Later: make_move, update text, check winner, switch current_player

def choose(symbol):
    global current_player
    current_player = symbol
    start_frame.destroy()      # remove the start screen
    build_board()              # show the grid

def build_board():
    board_frame = tk.Frame(window)
    board_frame.pack()
    for r in range(3):
        row_of_buttons = []
        for c in range(3):
            b = tk.Button(board_frame, text="", width=6, height=3, font=("Arial", 24),
                          command=lambda r=r, c=c: on_click(r, c))
            b.grid(row=r, column=c)
            row_of_buttons.append(b)
        buttons.append(row_of_buttons)

window = tk.Tk()
window.title("Tic-Tac-Toe")

start_frame = tk.Frame(window)
start_frame.pack(padx=20, pady=20)
tk.Label(start_frame, text="Player 1, choose:", font=("Arial", 18)).pack()
tk.Button(start_frame, text="X", width=6, font=("Arial", 24),
          command=lambda: choose("X")).pack(side="left", padx=10)
tk.Button(start_frame, text="O", width=6, font=("Arial", 24),
          command=lambda: choose("O")).pack(side="left", padx=10)

window.mainloop()
    

