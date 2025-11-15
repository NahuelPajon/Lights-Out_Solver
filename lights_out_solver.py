
"""
lights_out_solver.py

Solver para el juego Lights Out (Álgebra aplicada).
Genera la matriz del sistema en GF(2) y resuelve mediante eliminación Gaussiana en Z2.
"""

from copy import deepcopy

def index(i, j, n):
    return i*n + j

def build_system(board):
    n = len(board)
    N = n*n
    A = [[0]*N for _ in range(N)]
    b = [0]*N
    for i in range(n):
        for j in range(n):
            row = index(i,j,n)
            neighbors = [(i,j), (i-1,j), (i+1,j), (i,j-1), (i,j+1)]
            for (r,c) in neighbors:
                if 0 <= r < n and 0 <= c < n:
                    col = index(r,c,n)
                    A[row][col] = (A[row][col] + 1) % 2
            b[row] = board[i][j] % 2
    return A, b

def gauss_gf2(A, b):
    A = [row[:] for row in A]
    b = b[:]
    N = len(A)
    M = len(A[0]) if A else 0
    row = 0
    col = 0
    pivot_cols = []
    while row < N and col < M:
        sel = None
        for r in range(row, N):
            if A[r][col] == 1:
                sel = r
                break
        if sel is None:
            col += 1
            continue
        if sel != row:
            A[row], A[sel] = A[sel], A[row]
            b[row], b[sel] = b[sel], b[row]
        for r in range(N):
            if r != row and A[r][col] == 1:
                for c in range(col, M):
                    A[r][c] ^= A[row][c]
                b[r] ^= b[row]
        pivot_cols.append((row, col))
        row += 1
        col += 1
    for r in range(row, N):
        if all(v == 0 for v in A[r]) and b[r] != 0:
            return None

    x = [0]*M
    for idx in range(len(pivot_cols) - 1, -1, -1):
        r, c = pivot_cols[idx]
        val = b[r]
        for c2 in range(c + 1, M):
            if A[r][c2] == 1:
                val ^= x[c2]
        x[c] = val
    return x

def solve_lights_out(board):
    A, b = build_system(board)
    sol = gauss_gf2(A, b)
    return sol

def apply_solution(board, sol):
    n = len(board)
    result = [row[:] for row in board]
    for idx, val in enumerate(sol):
        if val == 1:
            i = idx // n
            j = idx % n
            neighbors = [(i,j), (i-1,j), (i+1,j), (i,j-1), (i,j+1)]
            for (r,c) in neighbors:
                if 0 <= r < n and 0 <= c < n:
                    result[r][c] ^= 1
    return result

def pretty_print(board):
    for row in board:
        print(' '.join(str(x) for x in row))

if __name__ == "__main__":
    # Tablero 9x9 solucionable
    board9x9 = [
        [1, 0, 0, 1, 1, 1, 0, 0, 0],
        [0, 1, 0, 0, 1, 0, 1, 0, 0],
        [0, 0, 1, 0, 0, 1, 1, 1, 0],
        [1, 0, 0, 1, 0, 0, 1, 0, 1],
        [1, 1, 0, 0, 1, 0, 0, 1, 1],
        [1, 0, 1, 0, 0, 1, 0, 0, 1],
        [0, 1, 1, 1, 0, 0, 1, 0, 0],
        [0, 0, 1, 0, 1, 0, 0, 1, 0],
        [0, 0, 0, 1, 1, 1, 0, 0, 1]
    ]
    board5x5 = [
        [1, 0, 0, 0, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 0],
        [0, 0, 0, 0, 1]
    ]
    board3x3 = [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]
    print("Cual tablero quiere resolver?")
    print("1. 3x3")
    print("2. 5x5")
    print("3. 9x9")
    opcion = 0
    while opcion == 0 or opcion > 3:
        opcion = int(input("Ingrese el numero del tablero que quiere resolver: "))
        if opcion == 1:
            board = board3x3
        elif opcion == 2:
            board = board5x5
        elif opcion == 3:
            board = board9x9
        else:
            print("Opcion no valida")
            opcion = 0



    print("Tablero inicial:")
    pretty_print(board)
    sol = solve_lights_out(board)
    print("\nSolución (vector):", sol)
    if sol is not None:
        final = apply_solution(board, sol)
        print("\nTablero luego de aplicar solución:")
        pretty_print(final)
        # Verificar que todas las luces estén apagadas
        all_zeros = all(all(x == 0 for x in row) for row in final)
        print("\n¿Todas las luces apagadas?", all_zeros)
    else:
        print("\nNo se encontró solución para este tablero (sistema inconsistente)")
