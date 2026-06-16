def input_int_numbers():
    try:
        return tuple(map(int, input().split()))
    except ValueError:
        raise TypeError('все числа должны быть целыми')


nums = None
while True:
    try:
        nums = input_int_numbers()
    except TypeError:
        continue
    else:
        break
print(*nums)
