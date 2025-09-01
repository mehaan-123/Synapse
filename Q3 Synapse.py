def max_damage(grid, m):
    n = len(grid)
    half = m // 2
    max_count = 0
    best_coord = None
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1: 
                count = 0
                for x in range(i - half, i + half + 1):
                    for y in range(j - half, j + half + 1):
                        if 0 <= x < n and 0 <= y < n:
                            count += grid[x][y]
                if count > max_count:
                    max_count = count
                    best_coord = (j, n - 1 - i)
    
    return max_count, best_coord
n = int(input("Enter size of the grid (n): "))
print("Enter the grid (each row with space-separated 0s and 1s):")
grid = []
for _ in range(n):
    row = list(map(int, input().split()))
    grid.append(row)
m = int(input("Enter blast size (m, odd number): "))
damage, coord = max_damage(grid, m)
print("Max damage (land cells destroyed):", damage)
if coord:
    print("Best coordinates to drop bomb:", coord)
else:
    print("No valid bomb drop point (all water under centers)")

