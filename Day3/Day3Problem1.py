with open("sampleInput.txt", "r", encoding="utf-8") as file:
    grid = [list(line.strip()) for line in file]

counterNumOfSquares = 0 
bool = False
counter = 0
for x in range(len(grid)):
    for y in range(len(grid[0])):
        if grid[x][y] == '#':
            print(x, y, grid[x][y])
        #for increment in range(0, len(grid)-1):
            #print('increment:', increment)
            #print('one across',  grid[1 + increment][y], 1+increment, y)
            #print('one down',  grid[x][increment + 1],x, increment + 1)
            #print('one diagnol',  grid[increment + 1][increment + 1], increment + 1,increment + 1)
        print('inside:',grid[x][y], x, y)
        if grid[x][y] == '#':
            counter += 1
            print('counter',counter)
        if counter == 4:
            counterNumOfSquares += 1
            counter = 0
print(counterNumOfSquares)