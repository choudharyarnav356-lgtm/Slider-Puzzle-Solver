import sys; args = sys.argv[1:]
import math
import time

starting = time.time()
def BFS (start, goal):
    if start == goal:
        print(in2D(start))
        print(f"Steps: 0")
        ending = time.time()
        print(f"Time: {ending - starting:.3f}s")
        return
    parseMe = [start]
    dctSeen = {start: None}

    while parseMe:
        node = parseMe.pop(0)
        for nbr in neighbors(node, goal, dctSeen):
            if nbr == goal: 
                return printPathIn2DBands(node, goal, dctSeen)
            parseMe.append(nbr)
            dctSeen.update({nbr: node})
    print(in2D(start))
    print(f"Steps: -1")
    ending = time.time()
    print(f"Time: {ending - starting:.3f}s")

def neighbors(node, graph, dctSeen):
    def swap(node, movement):
        n = list(node)
        n[ind] = n[ind+movement]
        n[ind+movement] = "_"
        return "".join(n)
    n = []
    r = math.floor(math.sqrt(len(graph)))
    c = math.ceil(math.sqrt(len(graph)))
    ind = node.index("_")
    row = ind//c
    col = ind%c
    
    # FIX: Check "not in dctSeen" instead of just checking the immediate parent
    if row>0 and swap(node, -c) not in dctSeen:
        n.append(swap(node, -c))
    if row<r-1 and swap(node, c) not in dctSeen:
        n.append(swap(node, c))
    if col>0 and swap(node, -1) not in dctSeen:
        n.append(swap(node, -1))
    if col<c-1 and swap(node, 1) not in dctSeen:
        n.append(swap(node, 1))
    return n

def in2D(node):
    s = ""
    r = math.floor(math.sqrt(len(node)))
    c = math.ceil(math.sqrt(len(node)))
    for i in range(r):
        s+=node[:c]+"\n"
        node = node[c:]
    return s

def constructPathFromGoalToRoot(node, goal, dctSeen):
    n = [goal]
    n.append(node)
    while dctSeen.get(node):
        node = dctSeen.get(node)
        n.append(node)
    n.reverse()
    return n

def printPathIn2DBands(node, goal, dctSeen):
    n = constructPathFromGoalToRoot(node, goal, dctSeen)
    c = math.ceil(math.sqrt(len(goal)))
    for band_start in range(0, len(n), 5):
        band_end = min(band_start + 5, len(n))
        line1 = ""
        for i in range(band_start, band_end):
            step = n[i]
            for j in range(0, c):
                line1 += step[j] + " "
            line1 += "     "
        print(line1)
        
        line2 = ""
        for i in range(band_start, band_end):
            step = n[i]
            for idx in range(c, 2 * c):
                line2 += step[idx] + " "
            line2 += "     "
        print(line2)
        
        line3 = ""
        for i in range(band_start, band_end):
            step = n[i]
            for idx in range(2 * c, 3 * c):
                line3 += step[idx] + " "
            line3 += "     "
        print(line3)
        print()
    ending = time.time()
    print(f"Steps: {len(n)-1}")
    print(f"Time: {ending - starting:.3f}s")
'''if(len(args) == 1):
    list1 = list(args[0])
    list1.remove('_')
    list1.sort()
    list1.append("_")
    g = "".join(list1)
    BFS(args[0],g)
else:
    BFS(args[0],args[1])'''
str1 = "123_56478"
str2 = "12345678_"
BFS(str1,str2)
#Arnav Choudhary, pd.3, 2028
