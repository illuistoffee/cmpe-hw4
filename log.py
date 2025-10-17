import time

def timestamp(function):
    def decorator(*args, **kwargs):
        print(f"{time.ctime()}")
        return function(*args, **kwargs)

    return decorator
