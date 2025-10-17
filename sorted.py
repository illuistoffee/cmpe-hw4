def reverse_sort_dictionary(d: dict):
    result = []
    for key in d:
        temp = (key, d[key])
        result.append(temp)
        result.sort(reverse=True)


    return result


