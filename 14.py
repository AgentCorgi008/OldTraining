from random import randint


class GamePole:
    instance = None

    def __new__(cls, *args, **kwargs):
        if cls.instance is None:
            cls.instance = super().__new__(cls)
        return cls.instance

    def __init__(self, n, m, total_mines):
        self.__pole_cells = [[Cell() for __ in range(m)] for _ in range(n)]
        self.__total_mines = total_mines

    @property
    def pole(self):
        return self.__pole_cells

    @property
    def mines(self):
        return self.__total_mines

    @mines.setter
    def mines(self, value):
        self.__total_mines = value

    def init_pole(self):
        self.close_all_cell()
        while self.mines:
            i, j = self.get_random_cell()
            if self.pole[i][j].is_mine:
                continue
            self.pole[i][j].is_mine = True
            self.count_near_cell(i, j)
            self.mines -= 1

    def count_near_cell(self, i, j):
        for _i in range(max(0, i - 1), min(i + 2, len(self.pole))):
            for _j in range(max(0, j - 1), min(j + 2, len(self.pole[0]))):
                if (i, j) == (_i, _j):
                    continue
                if not self.pole[_i][_j].is_mine:
                    self.pole[_i][_j].number += 1

    def close_all_cell(self):
        for row in self.pole:
            for cell in row:
                cell.is_open = False

    def get_random_cell(self):
        return randint(0, len(self.pole) - 1), randint(0, len(self.pole[0]) - 1)

    def open_cell(self, i, j):
        try:
            self.__pole_cells[i][j].is_open = True
        except IndexError:
            raise IndexError('некорректные индексы i, j клетки игрового поля')

    def show_pole(self):
        for row in self.pole:
            print(*row)


class Cell:
    def __init__(self):
        self.__is_mine = False
        self.__number = 0
        self.__is_open = False

    def __str__(self):
        return "*" if self.is_mine else f"{self.number}"

    def __repr__(self):
        return self.__str__()

    def __bool__(self):
        return not self.__is_open

    @property
    def is_mine(self):
        return self.__is_mine

    @is_mine.setter
    def is_mine(self, value):
        self.valid_bool(value)
        self.__is_mine = value

    @property
    def is_open(self):
        return self.__is_open

    @is_open.setter
    def is_open(self, value):
        self.valid_bool(value)
        self.__is_open = value

    @property
    def number(self):
        return self.__number

    @number.setter
    def number(self, value):
        self.valid_number(value)
        self.__number = value

    @staticmethod
    def valid_number(value):
        if type(value) != int or not 0 <= value <= 8:
            raise ValueError("недопустимое значение атрибута")

    @staticmethod
    def valid_bool(value):
        if type(value) != bool:
            raise ValueError("недопустимое значение атрибута")


pole = GamePole(10, 20, 10)  # создается поле размерами 10x20 с общим числом мин 10
pole2 = GamePole(1, 2, 1)
print(id(pole) == id(pole2))
pole.init_pole()
if pole.pole[0][1]:
    pole.open_cell(0, 1)
if pole.pole[3][5]:
    pole.open_cell(3, 5)
pole.open_cell(30, 100)  # генерируется исключение IndexError
pole.show_pole()