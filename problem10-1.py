with open("problem10.txt", 'r') as f:
    lines = f.read().splitlines()

pipes = {}

start = ()

for i, row in enumerate(lines):
    for j, ele in enumerate(row):
        if ele == ".":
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

distances = {start:0}


queue = [(start,0)]

while queue:
    curPos, curDistance = queue.pop(0)
    for pipe in pipes[curPos]:
        if pipe not in distances:
            distances[pipe] = curDistance + 1
            queue.append((pipe, curDistance+1))
print(max(distances.values()))
        