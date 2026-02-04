with open("problem10.txt", 'r') as f:
    lines = f.read().splitlines()

pipes = {}

start = ()
dotCount = 0
for i, row in enumerate(lines):
    for j, ele in enumerate(row):
        if ele == ".":
            dotCount += 1
            continue
        if ele == "S":
            start = (i,j)
            continue
        toAdd = []
        if ele == "|": #North South
            toAdd = [(i+1,j), (i-1,j)]
        elif ele == "-": #East West
            toAdd = [(i,j+1), (i,j-1)]
        elif ele == "L": #North East
            toAdd = [(i-1,j),(i,j+1)]
        elif ele == "J": #North West
            toAdd = [(i-1,j),(i,j-1)]
        elif ele == "7": #South West
            toAdd = [(i+1,j), (i,j-1)]
        elif ele == "F": #South East
            toAdd = [(i+1,j), (i,j+1)]
        pipes[(i,j)] = toAdd

connectStart = []
for coords in pipes.keys():
    if start in pipes[coords]:
        connectStart.append(coords)
pipes[start] = connectStart

inLoop = {start}


queue = [start]

while queue:
    curPos  = queue.pop(0)
    for pipe in pipes[curPos]:
        if pipe not in inLoop:
            inLoop.add(pipe)
            queue.append(pipe)




with open("loop.txt", "w") as f:
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            
            if (i,j) in inLoop or lines[i][j] == ".":
                f.write(lines[i][j])
            else:
                f.write("!")
        f.write("\n")

ans = 0
for i, row in enumerate(lines):
    for j, ele in enumerate(row):
        if ele == ".":
            for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                newR, newC = i+dr, j+dc
                if newR >= 0 and newR < len(lines) and newC >= 0 and newC < len(lines[0]):
                    if (newR, newC) in inLoop or lines[newR][newC] == ".":
                        pass
                    else:
                        break
            else:
                ans += 1
print(ans)