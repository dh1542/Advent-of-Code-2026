
def convert_input_to_2D_array():
    result = []
    with open("day3_input_test") as f:
        for line in f:
            result.append(list(line[:-1]))
    return result



forest_map = convert_input_to_2D_array()
        
    

square_count = 0
for i in range(len(forest_map)):
    trees_in_row = []
    
    for j in range(len(forest_map[i])):
        if forest_map[i][j] == '#':
            trees_in_row.append(j)
    print(f"Found trees in row: {trees_in_row}")
    
    # check distances down in columns
    for k in range(len(trees_in_row)):
        for l in range(k, len(trees_in_row)):
            distance = trees_in_row[l] - trees_in_row[k]
            print(distance)

        
    
    
            
            
