# Part 1

initial_value = 50

num_list = []
res_list = []
code = 0
with open("Day_1_input.txt", "r") as f:
    
    for line in f.readlines():
        direction = str(line[0])
        rotation = int(line[1:])%100
        # if rotation > 99:
            # rotation %= 99
        if direction == "L":
            num_list.append(-1*rotation)
        else:
            num_list.append(rotation)


    cur_val = initial_value
    with open("out.txt", "w") as log:
        for item in num_list:
            cur_val += item
            # print(cur_val)
            if cur_val < 0:
                cur_val += 100
            if cur_val >= 100:
                cur_val -= 100

            res_list.append(cur_val)
            log.write(f"{item} applied gives {cur_val}\n")
    print(f"Part 1: {res_list.count(0)}")



# Part 2
initial_value = 50

num_list = []
res_list = []
code_2 = 0
with open("Day_1_input.txt", "r") as f:
    
    for line in f.readlines():
        direction = str(line[0])
        rotation = int(line[1:])%100
        num_rotations = int(line[1:])//100
        code_2 += num_rotations

        if direction == "L":
            num_list.append(-1*rotation)
        else:
            num_list.append(rotation)

    cur_val = initial_value
    for item in num_list:
        cur_val += item
        if cur_val < 0:
            cur_val += 100
            code_2 += 1
        if cur_val >= 100:
            cur_val -= 100
            code_2 += 1

        res_list.append(cur_val)
    side_1 = 6698
    side_2 = 7848
    print(f"Soln must be {side_1} < SOLN < {side_2}")

    print(f"Part 2: {code_2}")
    print(code_2 > side_1 and code_2 < side_2)