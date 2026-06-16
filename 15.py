class Vector:
    def __init__(self, *args):
        self.coords = [i for i in args]

    def __len__(self):
        return len(self.coords)

    def __eq__(self, other):
        return self.coords == other.coords

    def __add__(self, other):
        if self.valid_len(other):
            return Vector(*self.proc_coords(other, '+'))
        else:
            raise ArithmeticError('размерности векторов не совпадают')

    def __radd__(self, other):
        return self + other

    def __iadd__(self, other):
        if type(other) == Vector:
            if self.valid_len(other):
                self.coords = self.proc_coords(other, '+')
            else:
                raise ArithmeticError('размерности векторов не совпадают')
        else:
            self.coords = self.proc_coords(other, '+')
        return self

    def __sub__(self, other):
        if self.valid_len(other):
            return Vector(*self.proc_coords(other, '-'))
        else:
            raise ArithmeticError('размерности векторов не совпадают')

    def __rsub__(self, other):
        return self - other

    def __isub__(self, other):
        if type(other) == Vector:
            if self.valid_len(other):
                self.coords = self.proc_coords(other, '-')
            else:
                raise ArithmeticError('размерности векторов не совпадают')
        else:
            self.coords = self.proc_coords(other, '-')
        return self

    def __mul__(self, other):
        if self.valid_len(other):
            return Vector(*self.proc_coords(other, '*'))
        else:
            raise ArithmeticError('размерности векторов не совпадают')

    def __rmul__(self, other):
        return self * other

    def __imul__(self, other):
        if type(other) == Vector:
            if self.valid_len(other):
                self.coords = self.proc_coords(other, '*')
            else:
                raise ArithmeticError('размерности векторов не совпадают')
        else:
            self.coords = self.proc_coords(other, '*')
        return self

    def proc_coords(self, other, oper):
        if type(other) == Vector:
            other = other.coords
        else:
            other = [other for _ in range(len(self))]
        return list(map(lambda x: eval("x[0]" + oper + "x[1]"), zip(self.coords, other)))

    def valid_len(self, other):
        return len(self) == len(other)

v1 = Vector(1, 2, 3)
v2 = Vector(4, 5, 6)
print((v1 + v2).coords)  # [5, 7, 9]
print((v1 - v2).coords)  # [-3, -3, -3]
print((v1 * v2).coords)  # [4, 10, 18]

v1 += 10
print(v1.coords)  # [11, 12, 13]
v1 -= 10
print(v1.coords)  # [1, 2, 3]
v1 += v2
print(v1.coords)  # [5, 7, 9]
v2 -= v1
print(v2.coords)  # [-1, -2, -3]

print(v1 == v2)  # False
print(v1 != v2)  # True