class TicTacToe:
    def __init__(self):
        self.pole = tuple(tuple(Cell() for __ in range(3)) for _ in range(3))

    def __getitem__(self, item):
        self.valid_index(item)
        if all(list(map(lambda x: type(x) == int, item))):
            data = self.pole[item[0]][item[1]].value
        else:
            if type(item[0]) == slice:
                data = self.get_slice_on_first_index(item)
            else:
                data = tuple(map(lambda x: x.value, self.pole[item[0]][item[1]]))
        return data

    def __setitem__(self, key, value):
        self.valid_index(key)
        if self.is_cell_free(key):
            self.pole[key[0]][key[1]].is_free = False
            self.pole[key[0]][key[1]].value = value
        else:
            raise ValueError('клетка уже занята')

    def get_slice_on_first_index(self, item):
        d = tuple(self.pole[item[0]])
        data = []
        for i in d:
            if type(item[1]) == slice:
                data.append(*list(map(lambda x: x.value, i[item[1]])))
            else:
                data.append(i[item[1]].value)
        return tuple(data)

    def is_cell_free(self, index):
        return bool(self.pole[index[0]][index[1]])

    def valid_index(self, index):
        for i in index:
            if type(i) == int and 0 <= i < len(self.pole):
                continue
            elif type(i) == slice:
                continue
            else:
                raise IndexError('неверный индекс клетки')

    def clear(self):
        for row in self.pole:
            for cell in row:
                cell.is_free = True
                cell.value = 0


class Cell:
    def __init__(self):
        self.is_free = True
        self.value = 0

    def __bool__(self):
        return self.is_free

    def __repr__(self):
        return f"{self.value}"


g = TicTacToe()
g.clear()
assert g[0, 0] == 0 and g[2, 2] == 0, "начальные значения всех клеток должны быть равны 0"
g[1, 1] = 1
g[2, 1] = 2
assert g[1, 1] == 1 and g[
    2, 1] == 2, "неверно отработала операция присваивания новых значений клеткам игрового поля (или, некорректно работает считывание значений)"

try:
    res = g[3, 0]
except IndexError:
    assert True
else:
    assert False, "не сгенерировалось исключение IndexError при считывании из несуществующей ячейки"

try:
    g[3, 0] = 5
except IndexError:
    assert True
else:
    assert False, "не сгенерировалось исключение IndexError при записи в несуществующую ячейку"

g.clear()
g[0, 0] = 1
g[1, 0] = 2
g[2, 0] = 3

assert g[0, :] == (1, 0, 0) and g[1, :] == (2, 0, 0) and g[:, 0] == (
1, 2, 3), "некорректно отработали срезы после вызова метода clear() и присваивания новых значений"

cell = Cell()
assert cell.value == 0, "начальное значение атрибута value класса Cell должно быть равно 0"
res = cell.is_free
cell.is_free = True
assert bool(cell), "функция bool вернула False для свободной клетки"