with open("day1_input") as f:
    ids = {}
    for id in f:
        id = id[:-1]
        if id not in ids:
            ids[id] = 1
        else:
            ids[id] += 1 

    ids = sorted(ids.items(), key=lambda x:x[1])
    print(int(ids[0][0]) * int(ids[1][0]) * int(ids[2][0]))

    
        