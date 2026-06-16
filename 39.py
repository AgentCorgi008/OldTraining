from random import randint, choice


class ShipMovingError(Exception):
    ...


class Ship:
    def __init__(self, length, tp=1, x=None, y=None):
        self._length = length
        self._tp = tp
        self._x = x
        self._y = y
        self._is_move = True
        self._cells = [1 for _ in range(length)]

    def __getitem__(self, item):
        return self._cells[item]

    def __setitem__(self, key, value):
        self._cells[key] = value

    def __repr__(self):
        return f"{self._length}: {*self._cells, }"

    @property
    def tp(self):
        return self._tp

    @property
    def length(self):
        return self._length

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    def set_start_coords(self, x, y):
        self._x = x
        self._y = y

    def get_start_coords(self):
        return self._x, self._y

    def move(self, go):
        if self._is_move:
            if self.tp == 1:
                self._x += go
            else:
                self._y += go
        else:
            raise ShipMovingError

    def is_collide(self, ship):
        self_coords = self.get_ship_coords()
        x_end = ship.length + 1 if ship.tp == 1 else 2
        y_end = ship.length + 1 if ship.tp == 2 else 2
        for i in range(-1, x_end):
            for j in range(-1, y_end):
                coords = (ship.x + i, ship.y + j)
                if coords in self_coords:
                    return True
        return False

    def get_ship_coords(self):
        return [(self._x + i, self._y) if self._tp == 1 else (self._x, self._y + i) for i in range(self.length)]

    def is_out_pole(self, size=10):
        x_end, y_end = self.get_ship_coords_end()
        if (self._x < 0 or x_end >= size) or (self._y < 0 or y_end >= size):
            return True
        return False

    def get_ship_coords_end(self):
        if self.length > 1:
            if self.tp == 1:
                x = self._x + self.length - 1
                y = self._y
            else:
                y = self._y + self.length - 1
                x = self._x
        else:
            x, y = self._x, self._y
        return x, y


class GamePole:
    def __init__(self, size):
        self._size = size
        self._ships = []
        self._pole = []

    def init(self):
        self._ships = [Ship(5 - i, tp=randint(1, 2)) for i in range(1, 5) for _ in range(i)]
        self._pole = [[0 for __ in range(self._size)] for _ in range(self._size)]
        self.set_ships_on_pole()

    def set_ships_on_pole(self):
        for ship in self._ships:
            while True:
                x, y = self.get_rand_coords()
                ship.set_start_coords(x, y)
                if not ship.is_out_pole(self._size) and self.is_clear_place_ship(ship):
                    self.set_ship(ship)
                    break

    def is_clear_place_ship(self, ship):
        x_end, y_end = ship.get_ship_coords_end()
        for i in range(max(0, ship.x - 1), min(self._size, x_end + 2)):
            for j in range(max(0, ship.y - 1), min(self._size, y_end + 2)):
                if self._pole[j][i] != 0:
                    return False
        return True

    def set_ship(self, ship):
        if ship.tp == 1:
            for i in range(ship.length):
                self._pole[ship.y][ship.x + i] = ship[i]
        else:
            for i in range(ship.length):
                self._pole[ship.y + i][ship.x] = ship[i]

    def get_rand_coords(self):
        return randint(0, self._size - 1), randint(0, self._size - 1)

    def move_ships(self):
        for ship in self._ships:
            try:
                pr_x, pr_y = ship.get_start_coords()
                move = choice([-1, 1])
                if self.is_able_set_moving_ship(ship, move, pr_x, pr_y):
                    continue
                elif self.is_able_set_moving_ship(ship, -move, pr_x, pr_y):
                    continue
            except ShipMovingError:
                continue

    def is_able_set_moving_ship(self, ship, move, pr_x, pr_y):
        ship.move(move)
        if ship.is_out_pole(self._size) or not self.set_moving_ship(ship, move):
            ship.set_start_coords(pr_x, pr_y)
            return False
        return True

    def set_moving_ship(self, ship, move):
        x_end, y_end = ship.get_ship_coords_end()
        if ship.tp == 1:
            if move > 0:
                if self.check_moving_sell_hort(x_end, ship.y):
                    self.set_moving_ship_cell(x_end, ship.y)
                    self.unset_moving_ship_cell(ship.x - 1, ship.y)
                    return True
                return False
            else:
                x = max(0, ship.x - 1)
                if self.check_moving_sell_hort(x - 1, ship.y):
                    self.set_moving_ship_cell(ship.x, ship.y)
                    self.unset_moving_ship_cell(x_end + 1, ship.y)
                    return True
                return False
        else:
            if move > 0:
                if self.check_moving_sell_vert(y_end, ship.x):
                    self.set_moving_ship_cell(ship.x, y_end)
                    self.unset_moving_ship_cell(ship.x, ship.y - 1)
                    return True
                return False
            else:
                y = max(0, ship.y - 1)
                if self.check_moving_sell_vert(y, ship.x):
                    self.set_moving_ship_cell(ship.x, ship.y)
                    self.unset_moving_ship_cell(ship.x, y_end + 1)
                    return True
                return False

    def check_moving_sell_hort(self, x, y):
        x_max = min(self._size, x + 2)
        y_min = max(0, y - 1)
        y_max = min(self._size, y + 2)
        return all(map(lambda c: c == 0, [self._pole[j][i] for i in range(x, x_max) for j in range(y_min, y_max)]))

    def check_moving_sell_vert(self, y, x):
        y_max = min(self._size, y + 2)
        x_min = max(0, x - 1)
        x_max = min(self._size, x + 2)
        return all(map(lambda c: c == 0, [self._pole[i][j] for i in range(y, y_max) for j in range(x_min, x_max)]))

    def set_moving_ship_cell(self, x, y):
        self._pole[y][x] = 1

    def unset_moving_ship_cell(self, x, y):
        self._pole[y][x] = 0

    def show(self):
        for row in self._pole:
            print(*row)

    def get_pole(self):
        return tuple(tuple(cell for cell in row) for row in self._pole)

    def get_ships(self):
        return self._ships

