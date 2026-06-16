from abc import ABC, abstractmethod


class Validator(ABC):
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value

    def is_on_limits(self, value):
        return self.min_value <= value <= self.max_value

    @abstractmethod
    def __call__(self, *args, **kwargs):
        """"""


class FloatValidator(Validator):
    def __init__(self, min_value, max_value):
        super().__init__(min_value, max_value)

    def __call__(self, value):
        if type(value) != float or not self.is_on_limits(value):
            raise ValueError('значение не прошло валидацию')
        return True


class IntegerValidator(Validator):
    def __init__(self, min_value, max_value):
        super().__init__(min_value, max_value)

    def __call__(self, value):
        if type(value) != int or not self.is_on_limits(value):
            raise ValueError('значение не прошло валидацию')
        return True


def is_valid(lst, validators):
    def valid(x, v):
        try:
            return v(x)
        except ValueError:
            return False

    return list(filter(lambda x: any(map(lambda v: valid(x, v), validators)), lst))


fv = FloatValidator(0, 10.5)
iv = IntegerValidator(-10, 20)
lst_out = is_valid([1, 4.5, -10.5, 100, True, 'abc', (1, 2)], validators=[fv, iv])  # [1, 4.5]
print(lst_out)
