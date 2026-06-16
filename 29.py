class Digit:
    def __init__(self, value):
        self.__is_valid(value)
        self.value = value

    @staticmethod
    def __is_valid(value):
        if type(value) not in (int, float):
            raise TypeError('значение не соответствует типу объекта')


class Integer(Digit):
    def __init__(self, value):
        self.__is_valid(value)
        super().__init__(value)

    @staticmethod
    def __is_valid(value):
        if type(value) != int:
            raise TypeError('значение не соответствует типу объекта')


class Float(Digit):
    def __init__(self, value):
        self.__is_valid(value)
        super().__init__(value)

    @staticmethod
    def __is_valid(value):
        if type(value) != float:
            raise TypeError('значение не соответствует типу объекта')


class Positive(Digit):
    def __init__(self, value):
        self.__is_valid(value)
        super().__init__(value)

    @staticmethod
    def __is_valid(value):
        if value < 0:
            raise TypeError('значение не соответствует типу объекта')


class Negative(Digit):
    def __init__(self, value):
        self.__is_valid(value)
        super().__init__(value)

    @staticmethod
    def __is_valid(value):
        if value > 0:
            raise TypeError('значение не соответствует типу объекта')


class PrimeNumber(Integer, Positive):
    pass


class FloatPositive(Float, Positive):
    pass


digits = [
    PrimeNumber(1), PrimeNumber(2), PrimeNumber(3),
    FloatPositive(1.), FloatPositive(2.), FloatPositive(3.),
    FloatPositive(4.), FloatPositive(5.)
]

lst_positive = list(filter(lambda x: isinstance(x, Positive), digits))
lst_float = list(filter(lambda x: isinstance(x, Float), digits))
obj = FloatPositive(-1.5)
