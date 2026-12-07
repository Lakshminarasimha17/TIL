n=4
board=[-1]*n

def safe(board,row,col,n):
    for i in range(row):
        if board[i]==col or abs(board[i]-col)==abs(i-row):
            return False
    return True

def solve(board,row,n):
    if row==n:
        print(board)
        return
    for col in range(n):
        if (safe(board,row,col,n)):
            board[row]=col