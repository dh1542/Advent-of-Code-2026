

def rearrange_program():
    with open("day2_input") as f:
        current_index = 0
        for instruction in f:
            original = list("roygbv")
            waypoints = list("rvbgyo")
            s = list(instruction[:-1])
            target_length = len(s)
            res = ""
            distance = 0

            previous_waypoint = 'r'
            while len(res) != target_length:
                current_waypoint = waypoints[0]
                original_index = original.index(current_waypoint)
                count = s.count(waypoints[0])

                if previous_waypoint != 'r':
                    distance += original.index(waypoints[0]) + (len(original) - original.index(previous_waypoint))
                for i in range(count):
                    c = waypoints[0]
                    res += c
                    distance += 6
                previous_waypoint = waypoints[0]
                waypoints.pop(0)
                if count > 0:
                    s.remove(current_waypoint)
               
                    
            
            print(res)

rearrange_program()

with open("day2_input_test") as f:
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
    f.close()




        
        


            