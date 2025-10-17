def allcaps(function):

    def wrapper():
        temp = function()
        if isinstance(temp, str):
            return temp.upper()
        return temp

    return wrapper
