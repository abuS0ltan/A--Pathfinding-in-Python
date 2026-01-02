from node import node

def main():
    map = [
        ['S', '.', '.', '#', '.'],
        ['#', '#', '.', '#', '.'],
        ['.', '.', '.', '.', '.'],
        ['.', '#', '#', '#', '.'],
        ['.', '.', '.', '#', 'G']
    ]
    possibleMoves=[(0,1),(1,0),(0,-1),(-1,0)]
    startPos = (0, 0)
    goalPos = (4,4)
    openList = []
    vistedList = []
    startNode = node(startPos)
    startNode.calculateHeuristic(goalPos)
    openList.append(startNode)
    
    # find the first step
    for move in possibleMoves:
        newPos = (startNode.position[0]+move[0],startNode.position[1]+move[1])
        if map[newPos[0]][newPos[1]] != '#' and (newPos[0] >= 0 and newPos[1] >= 0):
            newNode=node(newPos,startNode)
            newNode.calculateHeuristic(goalPos)
            newNode.g=1
            newNode.calculateAValue()
            openList.append(newNode)
            
    vistedList.append(startNode)
    openList.remove(startNode)
    
    while openList:
        openList.sort(key=lambda n: n.f)
        currentNode=openList[0]
        if currentNode.position==goalPos:
            path=[]
            totalCost=currentNode.g
            while currentNode:
                path.append(currentNode.position)
                currentNode=currentNode.parent
            path.reverse()
            print("Shortest path:", path)
            print(f"The total cost = {totalCost}")
            break
        openList.remove(currentNode)
        vistedList.append(currentNode)
        for move in possibleMoves:
            newPos = (currentNode.position[0]+move[0],currentNode.position[1]+move[1])
            if (len(map) > newPos[0] >= 0 and len(map[1]) > newPos[1] >= 0):
                if map[newPos[0]][newPos[1]] != '#':
                    newNode=node(newPos,currentNode)
                    newNode.calculateHeuristic(goalPos)
                    newNode.g=currentNode.g+1
                    newNode.calculateAValue()
                    if newNode not in vistedList:
                        if newNode in openList:
                            idx = openList.index(newNode)
                            if openList[idx].g > newNode.g:
                                openList[idx] = newNode
                        else:
                            openList.append(newNode)
                
if __name__ == "__main__":
    main()
