def d1p1():
# Day 1 Part 1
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
        with open("out_1.txt", "w") as log:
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


def d1p2():
# Day 1 Part 2
    initial_value = 50
    current_value = initial_value
    numbers_it_isnt = [2253, 6698, 7375, 7848, 7171, 7308]
    code_2 = 0
    # with open(f"d1p1_input.txt", "r") as f:
        # for line in f.readlines():
    test = ["R1000", "L1000", "L50", "R1", "L1", "L1", "R1", "R100", "R1"]

    for line in test:
        direction = str(line[0])
        rotation = int(line[1:])%100
        num_rotations = int(line[1:])//100




        code_2 += num_rotations

        if direction == "L":
            out_rotate = -1*rotation
        else:
            out_rotate = rotation

        current_value += out_rotate


        if current_value >= 100:
            current_value -= 100
            code_2 += 1
        elif current_value < 0:
            current_value += 100
            code_2 += 1
        elif current_value == 0:
            code_2 += 1
        print(F"current code = {code_2}")
    print(f"Total = {code_2}")
    # print(code_2 in numbers_it_isnt)


def d2p1():
    res_list = []
    with open("d2p1_input.txt", "r") as f:
        data = f.read()
        list_of_data = data.split(",")
        for prod_id in list_of_data:
            start, end = prod_id.split("-")
            val_list = list(range(int(start),int(end)))

            for num in val_list:
                num_str = str(num)
                if  len(num_str) % 2 == 0:
                    num_len = len(num_str)
                    mid = num_len // 2
                    first_half = num_str[:mid]
                    second_half = num_str[mid:]
                    if first_half == second_half:
                        res_list.append(num_str)
        
        
        sum_list = [int(x) for x in res_list]
        print(sum(sum_list))       







if __name__ == "__main__":
    d1p2()
