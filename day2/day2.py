with open("day2_input") as f:
    for instruction in f:
        idx = 0
        s = list("roygbv")
        distance = 0
        for c in instruction:
            if c == '\n': 
                break

            
            destination_index = s.index(c);
            if destination_index <= idx:
                distance += destination_index + (len(s) - idx)
         
            else:
                distance += abs(idx - destination_index)
            idx = destination_index
        
        print(distance)
            


s = list("roygbv")
print(s)
# r -> 0
# o -> 1