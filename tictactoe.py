import tkinter as tk
import random

current_player = None   # will become "X" or "O"
waiting_for_ai = False #ai move flag
ai_level = None # None = two humans, otherwise "easy", "medium" or "hard"
buttons = []

def new_board() -> list:
   board = [
      [None, None, None],
      [None, None, None],
      [None, None, None],
   ] 
   return board

board = new_board()

def make_move(board, pos, player):
    board[pos[0]][pos[1]] = player

def play_move(row, col):
    global current_player
    print(current_player, "clicked", row, col)
    
    make_move(board, (row,col), current_player)
    buttons[row][col].config(text=current_player)
    
    winner = get_winner(board)
    if winner: 
        game_over()
        message = winner + " wins!"
        window.after(1000, lambda: show_end_screen_win(message))
        return True
    
    if is_draw(board): 
        game_over()
        window.after(1000,lambda: show_end_screen_draw())
        return True        
        
    if current_player == "O":
            current_player = "X"
    else: current_player = "O"

    return False

def game_over():
    for row in buttons:
        for b in row:
            b.config(state="disabled")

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
            return (combo[0])
        
    return None

def is_draw(board):
    if all(None not in row for row in board):
        if get_winner(board) == None: return True
    return False

def on_click(row, col):
    global waiting_for_ai
    if waiting_for_ai or board[row][col] is not None: 
        return

    if play_move(row,col): return

    if ai_level is None:   # two humans: no AI turn
        return

    waiting_for_ai = True
    window.after(1000,lambda: ai_turn())

def ai_turn():
    global waiting_for_ai
    if ai_level == "easy":
        move = random_ai(board)
    elif ai_level == "medium":   
        move = find_winning_and_losing_moves_ai(board, current_player)
    elif ai_level == "hard":
        move = minimax_ai(board,current_player)

    play_move(move[0], move[1])
    waiting_for_ai = False

def choose_ai(level):
    global current_player, ai_level
    current_player = "X"
    ai_level = level
    computer_frame.destroy()
    build_board()


def choose_player(symbol):
    global current_player
    current_player = symbol
    human_frame.destroy()      # remove the start screen
    build_board()              # show the grid

def build_board():
    global board_frame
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

def show_end_screen_win(message):
    board_frame.destroy()

    global end_frame
    end_frame = tk.Frame(window)
    end_frame.pack()
    canvas = tk.Canvas(end_frame, width=300, height=300, bg="white", highlightthickness=0)
    canvas.pack()

    # Make confetti pieces above the top edge, each with its own speed
    colors = ["red", "gold", "blue", "green", "purple", "orange"]
    pieces = []
    for _ in range(60):
        x = random.randint(0, 300)
        y = random.randint(-300, 0)
        piece = canvas.create_rectangle(x, y, x + 8, y + 12,
                                        fill=random.choice(colors), outline="")
        pieces.append((piece, random.uniform(2, 6)))

    # Text is created last so it's drawn on top of the confetti
    canvas.create_text(150, 150, text=message, font=("Arial", 28, "bold"))

    def fall():
        if not canvas.winfo_exists():     # stop once the screen is gone
            return
        for piece, speed in pieces:
            canvas.move(piece, 0, speed)
            if canvas.coords(piece)[1] > 300:   # past the bottom? back to the top
                canvas.move(piece, 0, -320)
        window.after(30, fall)            # about 33 frames per second

    fall()
    
    window.after(10000, lambda f=end_frame: replay(f))
    tk.Button(end_frame, text="Play again", font=("Arial", 18), 
              command=lambda: replay(end_frame)).pack(pady=10)

def show_end_screen_draw():
    board_frame.destroy()

    global end_frame
    end_frame = tk.Frame(window)
    end_frame.pack()
    canvas = tk.Canvas(end_frame, width=300, height=300, bg="white", highlightthickness=0)
    canvas.pack()

    canvas.create_text(150, 150, text = "Draw", font=("Arial", 28, "bold"))

    window.after(10000, lambda f=end_frame: replay(f))
    tk.Button(end_frame, text="Play again", font=("Arial", 18), 
              command=lambda: replay(end_frame)).pack(pady=10)

def replay(end_frame):
    if not end_frame.winfo_exists():   # already replayed, so ignore
        return
    
    global board, current_player, waiting_for_ai, ai_level
    end_frame.destroy()
    board = new_board()
    buttons.clear()
    current_player = None
    waiting_for_ai = False
    ai_level = None
    window.title("Tic-Tac-Toe")
    build_start_screen()

def legal_moves(board):
    moves = []

    for r in range(3):
        for c in range(3):
            if board[r][c] is None:
                moves.append((r,c))

    return moves

def random_ai(board):
    return random.choice(legal_moves(board))

def find_winning_and_losing_moves_ai(board, player):
    opponent = "X" if player == "O" else "O"

    for move in legal_moves(board):
        r = move[0]
        c = move[1]
        board_copy = [row[:] for row in board]
        make_move(board_copy, (r,c), player)
        if get_winner(board_copy):
            return move

    for move in legal_moves(board):
        r = move[0]
        c = move[1]
        board_copy = [row[:] for row in board]
        make_move(board_copy, (r,c), opponent)
        if get_winner(board_copy):
            return move

    return random_ai(board)

def minimax_scores(board, player):
    opponent = "X" if player == "O" else "O"

    if get_winner(board) == "X":
        return 10
    elif get_winner(board) == "O":
        return -10
    elif is_draw(board):
        return 0

    scores = []
    for move in legal_moves(board):
        r = move[0]
        c = move[1]
        board_copy = [row[:] for row in board]
        make_move(board_copy, (r,c), player)
        
        score = minimax_scores(board_copy, opponent)
        scores.append(score)

    if player == "X":
        return max(scores)
    else: 
        return min(scores)

def minimax_ai(board, player):
    for move in legal_moves(board):
        r = move[0]
        c = move[1]
        board_copy = [row[:] for row in board]
        make_move(board_copy, (r,c), player)
        if minimax_scores(board_copy, player) == -10:
            return move

    for move in legal_moves(board):
        r = move[0]
        c = move[1]
        board_copy = [row[:] for row in board]
        make_move(board_copy, (r,c), player)
        if minimax_scores(board_copy, player) == 0:
            return move

    return random_ai(board)



window = tk.Tk()
window.title("Tic-Tac-Toe")

def build_start_screen():
    global start_frame
    start_frame = tk.Frame(window)
    start_frame.pack(padx=20, pady=20)
    tk.Label(start_frame, text="Choose Mode", font = ("Arial", 18)).pack()
    tk.Button(start_frame, text="Human", width=8, font=("Arial", 24),
              command=lambda: choose_human()).pack(side="left", padx=10)
    tk.Button(start_frame, text="Computer", width=8, font=("Arial", 24),
              command=lambda: choose_computer()).pack(side="left", padx=10)

def choose_human():
    global human_frame
    start_frame.destroy()
    human_frame = tk.Frame(window)
    human_frame.pack(padx=20, pady=20)
    tk.Label(human_frame, text="Player 1, choose:", font=("Arial", 18)).pack()
    tk.Button(human_frame, text="X", width=6, font=("Arial", 24), 
              command=lambda: choose_player("X")).pack(side="left", padx=10)
    tk.Button(human_frame, text="O", width=6, font=("Arial", 24),
              command=lambda: choose_player("O")).pack(side="left", padx=10)
    
def choose_computer():
    global computer_frame
    start_frame.destroy()
    computer_frame = tk.Frame(window)
    computer_frame.pack(padx=20, pady=20)
    tk.Label(computer_frame, text="Choose difficulty:", font=("Arial", 18)).pack()
    tk.Button(computer_frame, text="Easy", width=7, font=("Arial", 24), 
              command=lambda: choose_ai("easy")).pack(side="left", padx=10)
    tk.Button(computer_frame, text="Medium", width=7, font=("Arial", 24),
              command=lambda: choose_ai("medium")).pack(side="left", padx=10)
    tk.Button(computer_frame, text = "Hard", width=7, font = ("Arial", 24), 
              command=lambda: choose_ai("hard")).pack(side="left", padx=10)

build_start_screen()

window.mainloop()



