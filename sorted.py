def reverse_sort_dictionary(d: dict):
    result = []

    for key in d:
        phonenum = d[key]
        temp = (key, phonenum[0])

        result.append(temp)
        result.sort(reverse=True)


    return result

