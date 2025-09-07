from collections import defaultdict
from collections import deque

class unionfind():
    def __init__(self, size):
        self.parents = []
        for i in range(size):
            self.parents.append(i)
        self.rank = [0]*size

    def find(self,x):
        if self.parents[x] != x:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    
    def union(self, x, y):
        rootx = self.find(x)
        rooty = self.find(y)

        if rootx==rooty:
            return 
        if self.rank[rootx]>self.rank[rooty]:
            self.parents[rooty]=rootx
        elif self.rank[rootx]<self.rank[rooty]:
            self.parents[rootx]=rooty
        else:
            self.parents[rooty]=rootx
            self.rank[rooty]+=1
print("--- Running Test Case 1 ---")
uf = unionfind(5)

print(uf.parents,uf.rank)
uf.union(0, 1)
print(uf.parents,uf.rank)
uf.union(2, 3)
print(uf.parents,uf.rank)

uf.union(1, 3)
print(uf.parents,uf.rank)


# Expected: All should have the same parent
print("Parent of 0:", uf.find(0))
print("Parent of 1:", uf.find(1))
print("Parent of 2:", uf.find(2))
print("Parent of 3:", uf.find(3))
print("Parent of 4:", uf.find(4))