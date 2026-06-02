def find_empty(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return (i, j)
    return None

def is_valid(grid, num, pos):
    row, col = pos
    
    for j in range(9):
        if grid[row][j] == num and j != col:
            return False
    
    for i in range(9):
        if grid[i][col] == num and i != row:
            return False
    
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == num and (i, j) != (row, col):
                return False
    
    return True

def solve(grid):
    empty = find_empty(grid)
    if not empty:
        return True
    
    row, col = empty
    
    for num in range(1, 10):
        if is_valid(grid, num, (row, col)):
            grid[row][col] = num
            
            if solve(grid):
                return True
            
            grid[row][col] = 0
    
    return False

print("Введите судоку 9x9 (0 - пустая клетка)")
grid = []
for i in range(9):
    while True:
        row = list(map(int, input(f"Строка {i+1}: ").split()))
        if len(row) == 9:
            grid.append(row)
            break
        print("Введите 9 чисел")

if solve(grid):
    print("\nРешённое судоку:")
    for row in grid:
        print(' '.join(map(str, row)))
else:
    print("\nРешений не найдено")
