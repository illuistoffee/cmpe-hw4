def cacti_number(array):
    cacti = 0
    can_plant = False
    rows = len(array)
    columns = len(array[0])
    temp = array #had to make this temp array so the code would register that a
                 # theoretical cacti had been planted and couldn't plant another one next to it

    for i in range(rows):
        for j in range(columns):
            if temp[i][j] == 0:
                can_plant = True
                if i >0 and temp[i-1][j] == 1:
                    can_plant = False
                if i < rows - 1 and temp[i+1][j] == 1:
                    can_plant = False
                if j>0 and temp[i][j-1] == 1:
                    can_plant = False
                if j < columns - 1 and temp[i][j+1] == 1:
                    can_plant = False

            if array[i][j] == 1:
                can_plant = False

            if can_plant:
                temp[i][j] = 1
                cacti +=1


    return cacti

