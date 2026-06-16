from random import randint


class TicTacToe:
    FREE_CELL = 0  # свободная клетка
    HUMAN_X = 1  # крестик (игрок - человек)
    COMPUTER_O = 2  # нолик (игрок - компьютер)

    def __init__(self):
        self.pole = tuple(tuple(Cell() for __ in range(3)) for _ in range(3))
        self.__is_human_win = False
        self.__is_computer_win = False
        self.__is_draw = False

    def __bool__(self):
        return not self.is_human_win and not self.__is_computer_win and not self.is_draw

    def __getitem__(self, item):
        self.valid_index(item)
        return self.pole[item[0]][item[1]].value

    def __setitem__(self, key, value):
        self.valid_index(key)
        self.pole[key[0]][key[1]].value = value
        self.check_winner()

    @property
    def is_human_win(self):
        return self.__is_human_win

    @is_human_win.setter
    def is_human_win(self, value):
        self.__is_human_win = value

    @property
    def is_computer_win(self):
        return self.__is_computer_win

    @is_computer_win.setter
    def is_computer_win(self, value):
        self.__is_computer_win = value

    @property
    def is_draw(self):
        return self.__is_draw

    @is_draw.setter
    def is_draw(self, value):
        self.__is_draw = value

    def init(self):
        self.is_human_win = False
        self.is_computer_win = False
        self.__is_draw = False
        for row in self.pole:
            for cell in row:
                cell.value = self.FREE_CELL

    def human_go(self):
        i, j = self.get_human_choice()
        self.set_pole_cell(i, j, self.HUMAN_X)

    def computer_go(self):
        i, j = self.get_computer_choice()
        self.set_pole_cell(i, j, self.COMPUTER_O)

    def set_pole_cell(self, i, j, player_value):
        while not bool(self.pole[i][j]):
            if player_value == 1:
                i, j = self.get_human_choice()
            else:
                i, j = self.get_computer_choice()
        self[i, j] = player_value

    @staticmethod
    def get_human_choice():
        return list(map(int, input().split()))

    @staticmethod
    def get_computer_choice():
        return list([randint(0, 2) for _ in range(2)])

    def check_winner(self):
        winner = self.check_all_variants()
        if winner == self.HUMAN_X:
            self.is_human_win = True
        elif winner == self.COMPUTER_O:
            self.is_computer_win = True
        elif winner is None and not self.free_cells_left():
            self.is_draw = True

    def check_all_variants(self):
        horiz = self.check_horisontal(self.pole)
        if horiz:
            return horiz
        vertic = self.check_vertical()
        if vertic:
            return vertic
        diag = self.check_diagonals()
        if diag:
            return diag
        return None

    def check_horisontal(self, pole):
        for row in pole:
            r = [i.value for i in row]
            if len(set(r)) == 1 and self.FREE_CELL not in set(r):
                return r.pop()
        return None

    def check_vertical(self):
        tr_pole = tuple(tuple(self.pole[j][i] for j in range(3)) for i in range(3))
        return self.check_horisontal(tr_pole)

    def check_diagonals(self):
        rl_diag = set([self.pole[i][i].value for i in range(3)])
        if len(rl_diag) == 1 and self.FREE_CELL not in rl_diag:
            return rl_diag.pop()
        lr_diag = set([self.pole[i][2 - i].value for i in range(3)])
        if len(lr_diag) == 1 and self.FREE_CELL not in lr_diag:
            return lr_diag.pop()
        return None

    def free_cells_left(self):
        for row in self.pole:
            r = [i.value for i in row]
            if self.FREE_CELL in set(r):
                return True
        else:
            return False

    def show(self):
        for row in self.pole:
            print(*row)

    def valid_index(self, index):
        for i in index:
            if type(i) != int or not 0 <= i < len(self.pole):
                raise IndexError('некорректно указанные индексы')


class Cell:
    def __init__(self):
        self.value = 0

    def __bool__(self):
        return self.value == 0

    def __str__(self):
        return f"{self.value}"

    def __repr__(self):
        return self.__str__()


game = TicTacToe()
game.init()
step_game = 0
while game:
    game.show()

    if step_game % 2 == 0:
        game.human_go()
    else:
        game.computer_go()

    step_game += 1


game.show()

if game.is_human_win:
    print("Поздравляем! Вы победили!")
elif game.is_computer_win:
    print("Все получится, со временем")
else:
    print("Ничья.")
