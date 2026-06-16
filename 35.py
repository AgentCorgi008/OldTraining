# здесь объявляйте класс
class TupleLimit(tuple):
    def __new__(cls, lst, max_length):
        if len(lst) > max_length:
            raise ValueError('число элементов коллекции превышает заданный предел')
        return super().__new__(cls, lst)

    def __repr__(self):
        return " ".join(map(str, self))

    def __str__(self):
        return self.__repr__()


digits = list(map(float, input().split()))  # эту строчку не менять (коллекцию digits также не менять)

# здесь создавайте объект класса
try:
    tl = TupleLimit(digits, 5)
except ValueError as v:
    print(v)
else:
    print(tl)
