# здесь пишется программа
from random import randint


class Cell:
    def __init__(self, around_mines, mine):
        self.around_mines = around_mines
        self.mine = mine
        self.fl_open = False


class GamePole:
    def __init__(self, size, mines):
        self.size = size
        self.mines = mines
        self.pole = self.init()

    def init(self):
        pole = [[Cell(0, False) for i in range(self.size)] for i in range(self.size)]
        self.set_mines(pole)
        return pole

    def set_mines(self, pole):
        while self.mines > 0:
            i, j = self.set_rd_index()
            if pole[i][j].mine:
                continue
            pole[i][j].mine = True
            self.set_around_mines(pole, i, j)
            self.mines -= 1

    def set_around_mines(self, pole, i, j):
        for p_i in range(max(0, i - 1), min(i + 2, self.size)):
            for p_j in range(max(0, j - 1), min(j + 2, self.size)):
                if (i, j) == (p_i, p_j):
                    continue
                pole[p_i][p_j].around_mines += 1

    def set_rd_index(self):
        return randint(0, self.size - 1), randint(0, self.size - 1)

    def show(self):
        for row in self.pole:
            for c in row:
                if c.mine:
                    cell = "*"
                elif not c.fl_open:
                    cell = "#"
                else:
                    cell = c.around_mines
                print(cell, end=" ")
            print()


pole_game = GamePole(10, 12)
pole_game.show()
