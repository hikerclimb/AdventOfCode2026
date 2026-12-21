with open("sampleInput.txt", "r", encoding="utf-8") as file:
    grid = [list(line.strip()) for line in file]



counterlengthOfSquares = 0 
counter = 0

for x in range(0,len(grid)):
    for y in range(0,len(grid[0])):
        for length in range(1, len(grid)+1):
            if x+length < len(grid) and y+length < len(grid):
                if grid[x][y] == '#' and grid[x][y +length] == '#' and grid[x+length][y] == '#' and grid[x+length][y+length] == '#':
                    counterlengthOfSquares +=1
print(counterlengthOfSquares)
