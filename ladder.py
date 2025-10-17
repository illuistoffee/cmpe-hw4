def my_steps(n: int):
    a, b = 0, 1
    if not (1<=n<=25):
        raise ValueError('n is out of bounds')

    for _ in range(n):
        a, b = b, a + b

    return b


