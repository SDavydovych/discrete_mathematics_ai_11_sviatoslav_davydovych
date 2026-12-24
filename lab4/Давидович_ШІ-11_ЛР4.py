G = [("1","2",2),
     ("1","3",5),
     ("1","4",6),
     ("2","5",7),
     ("2","7",7),
     ("3","5",5),
     ("3","6",4),
     ("4","6",3),
     ("4","7",1),
     ("5","8",4),
     ("5","9",1),
     ("6","8",4),
     ("6","10",2),
     ("7","9",3),
     ("7","10",2),
     ("8","11",3),
     ("9","11",6),
     ("10","11",4),
]

def find_MST(graph: list) -> list:
    V = set([e for a,b,_ in graph for e in (a,b)])
    DSU = {x:x for x in V}

    G_sort = graph
    G_sort.sort(key=lambda edge: edge[2])

    MST = []
    step = 1
    while(len(G_sort)!=0):
        edge = G_sort[0]

        root0 = edge[0]
        next = root0
        while (DSU[next]!=next):
            temp = DSU[next]
            DSU[next] = DSU[temp]
            next = temp
        root0 = next

        root1 = edge[1]
        next = root1
        while (DSU[next]!=next):
            temp = DSU[next]
            DSU[next] = DSU[temp]
            next = temp
        root1=next

        if (root0==root1):
           G_sort.pop(0)
           continue

        DSU[root0]=DSU[root1]
        MST.append(edge)
        G_sort.pop(0)

        print(f"крок {step:<3}: побудова ребра ({edge[0]:<3}->{edge[1]:<3})")
        step+=1

    Matrix = {i:{e: "-" for e in V} for i in V}
    for a,b,w in MST:
        Matrix[a][b]=w
        Matrix[b][a]=w

    V_sorted = sorted(V)
    V_sorted.sort(key=lambda edge: int(edge))
    print("Матриця суміжності MST:")
    print("    "+"|".join(f"{e:<3}" for e in V_sorted))
    for a in V_sorted:
        print(f"{a:<3}"+"|", end="")
        print("|".join([f"{Matrix[a][b]:<3}" for b in V_sorted]))

    return MST

find_MST(G)