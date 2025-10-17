def merge_list(l1: list, l2: list):
    for i in l1 + l2:
        if not isinstance(i, int):
            raise TypeError("List is not just integers.")

    result = l1 + l2
    length = len(result) -1

    for i in range(length):

        for j in range(0, length-i):
             temp = result[j]
             if result[j] > result[j+1]:
                temp = result[j+1]
                result[j+1] = result[j]
                result[j] = temp

    return result