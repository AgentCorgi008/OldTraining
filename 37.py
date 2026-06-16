# здесь объявляйте классы CellException, CellIntegerException, CellFloatException, CellStringException
class CellException(Exception):
    pass


class CellIntegerException(CellException):
    pass


class CellFloatException(CellException):
    pass


class CellStringException(CellException):
    pass


# здесь объявляйте классы CellInteger, CellFloat, CellString
class Cell:
    def __init__(self):
        self._value = None

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, value):
        self.is_valid(value)
        self._value = value

    def is_valid(self, value):
        raise NotImplementedError


class CellInteger(Cell):
    def __init__(self, min_value, max_value):
        super().__init__()
        self._min_value = min_value
        self._max_value = max_value

    def is_valid(self, value):
        if not self._min_value <= value <= self._max_value:
            raise CellIntegerException('значение выходит за допустимый диапазон')


class CellFloat(Cell):
    def __init__(self, min_value, max_value):
        super().__init__()
        self._min_value = min_value
        self._max_value = max_value

    def is_valid(self, value):
        if not self._min_value <= value <= self._max_value:
            raise CellFloatException('значение выходит за допустимый диапазон')


class CellString(Cell):
    def __init__(self, min_length, max_length):
        super().__init__()
        self._min_length = min_length
        self._max_length = max_length

    def is_valid(self, value):
        if not self._min_length <= len(value) <= self._max_length:
            raise CellStringException('длина строки выходит за допустимый диапазон')


# здесь объявляйте класс TupleData
class TupleData:
    def __init__(self, *args):
        self._tp = args

    def __len__(self):
        return len(self._tp)

    def __getitem__(self, item):
        self.is_valid_index(item)
        return self._tp[item]

    def __setitem__(self, key, value):
        self.is_valid_index(key)
        self._tp[key].value = value

    def __iter__(self):
        for x in self._tp:
            yield x.value

    def is_valid_index(self, index):
        if type(index) != int or not 0 <= index <= len(self) - 1:
            raise IndexError


# эти строчки в программе не менять!
ld = TupleData(CellInteger(0, 10), CellInteger(11, 20), CellFloat(-10, 10), CellString(1, 100))

try:
    ld[0] = 1
    ld[1] = 20
    ld[2] = -5.6
    ld[3] = "Python ООП"
except CellIntegerException as e:
    print(e)
except CellFloatException as e:
    print(e)
except CellStringException as e:
    print(e)
except CellException:
    print("Ошибка при обращении к ячейке")
except Exception:
    print("Общая ошибка при работе с объектом TupleData")
