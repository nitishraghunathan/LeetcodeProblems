class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        queue = []
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    queue.append([i,j])
        visited = set()
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        counter = -1
        while queue:
            size = len(queue)
            for i in range(size):
                i, j = queue.pop(0)
                location = f"{i}{j}"
                if location not in visited:
                    visited.add(location)
                    for direction in directions:
                        x, y = direction[0]+i, direction[1]+j
                        if x < 0 or y <0 or x > len(grid)-1 or y > len(grid[x])-1 or grid[x][y]!=1:
                            continue
                        grid[x][y] = 2
                        queue.append([x,y])
            counter+=1
        
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] ==1:
                    return -1
        return counter if counter!=-1 else 0
                    



        