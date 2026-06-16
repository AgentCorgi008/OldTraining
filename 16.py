class IntegerValue:

    def __set_name__(self, owner, name):
        self.name = "__" + name

    def __get__(self, instance, owner):
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if self.is_validate(value):
            setattr(instance, self.name, value)
        else:
            raise ValueError('возможны только целочисленные значения')

    @staticmethod
    def is_validate(value):
        return type(value) == int


class CellInteger:
    value = IntegerValue()

    def __init__(self, start_value=0):
        self.value = start_value


class TableValues:
    def __init__(self, rows, cols, cell=None):
        self.rows = rows
        self.cols = cols
        if cell is not None:
            self.cell = cell
        else:
            raise ValueError('параметр cell не указан')
        self.cells = [[cell() for __ in range(self.cols)] for _ in range(self.rows)]

    def __getitem__(self, item):
        return self.cells[item[0]][item[1]].value

    def __setitem__(self, key, value):
        self.cells[key[0]][key[1]].value = value


table = TableValues(2, 3, cell=CellInteger)
print(table[0, 1])
table[1, 1] = 10
table[0, 0] = 1 # генерируется исключение ValueError

# вывод таблицы в консоль
for row in table.cells:
    for x in row:
        print(x.value, end='\t')
    print()