import math
import tkinter
import time

root = tkinter.Tk()
size = 500
board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
ai = -1  #(change to 1 for AI first)

canvas = tkinter.Canvas(root, width=size, height=size)
canvas.pack()

canvas.create_line(size / 3, 0, size / 3, size)
canvas.create_line(2 / 3 * size, 0, 2 / 3 * size, size)
canvas.create_line(0, size / 3, size, size / 3)
canvas.create_line(0, 2 / 3 * size, size, 2 / 3 * size)
root.title('Tic Tac Toe')

def done(board):
 
    for y in board:
        if y[0] == y[1] == y[2] != 0:
            return y[0]
 
    for x in range(3):
        if board[0][x] == board[1][x] == board[2][x] != 0:
            return board[0][x]

    if board[0][0] == board[1][1] == board[2][2] != 0:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != 0:
        return board[0][2]

    for row in board:
        for cell in row:
            if cell == 0:
                return None
    return 0

def minimax(board, depth, maximizing):
    winner = done(board)
    if winner is not None:
        if winner == ai:
            return 10 - depth, -1, -1
        elif winner != 0:
            return depth - 10, -1, -1
        else:
            return 0, -1, -1

    best = -20 if maximizing else 20
    bestx, besty = -1, -1
    
    player = ai if maximizing else -ai
    
    positions = [(1, 1), (0, 0), (2, 2), (0, 2), (2, 0), (0, 1), (1, 0), (1, 2), (2, 1)]
    
    for py, px in positions:
        if board[py][px] == 0:
            board[py][px] = player
            val = minimax(board, depth + 1, not maximizing)
            board[py][px] = 0
            
            v = val[0]
            if maximizing:
                if v > best:
                    best = v
                    bestx, besty = px, py
            else:
                if v < best:
                    best = v
                    bestx, besty = px, py
    
    return best, bestx, besty

def callback(event):
    x = math.floor(event.x * 3 / size)
    y = math.floor(event.y * 3 / size)
    
    if board[y][x] == 0:
        board[y][x] = -ai
        drawmove(x + y * 3, -ai)
        if done(board) is not None:
            endgame()
            return
        drawmove(AImove(), ai)
        if done(board) is not None:
            endgame()

def drawmove(a, player):
    x = a % 3 * size / 3
    y = math.floor(a / 3) * size / 3
    if player == 1:
        canvas.create_line(x + 2, y + 2, x + size / 3 - 2, y + size / 3 - 2, fill="red", width=2)
        canvas.create_line(x + size / 3 - 2, y + 2, x + 2, y + size / 3 - 2, fill="red", width=2)
    else:
        canvas.create_oval(x + 2, y + 2, x + size / 3 - 2, y + size / 3 - 2, outline="red", width=2)

def AImove():
    _, bestx, besty = minimax(board, 0, True)
    flat = besty * 3 + bestx
    board[besty][bestx] = ai
    return flat

def endgame():
    result = done(board)
    if result == ai:
        canvas.create_text(size / 2, size / 2, fill="darkblue", font="Times 30 bold", text="Comp Wins!")
    elif result == -ai:
        canvas.create_text(size / 2, size / 2, fill="darkblue", font="Times 30 bold", text="You Win!")
    else:
        canvas.create_text(size / 2, size / 2, fill="darkblue", font="Times 30 bold", text="Cat!")
    canvas.update()
    time.sleep(3)
    root.destroy()

canvas.bind("<Button-1>", callback)
if ai == 1:
    drawmove(AImove(), ai)
    
root.mainloop()