class Vector:
    def __init__(self, *args):
        self.coords = [*args]

    def __len__(self):
        return len(self.coords)

    def __add__(self, other):
        self.valid_size(other)
        v = list(map(lambda x: x[0] + x[1], zip(self.coords, other.coords)))
        return self.make_vector(v)

    def __iadd__(self, other):
        return self + other

    def __sub__(self, other):
        self.valid_size(other)
        v = list(map(lambda x: x[0] - x[1], zip(self.coords, other.coords)))
        return self.make_vector(v)

    def __isub__(self, other):
        return self - other

    def make_vector(self, coords):
        try:
            return self.__class__(*coords)
        except ValueError:
            return Vector(*coords)

    def valid_size(self, other):
        if len(self) != len(other):
            raise TypeError('размерности векторов не совпадают')

    def get_coords(self):
        return tuple(self.coords)


class VectorInt(Vector):
    def __init__(self, *args):
        self.check_values(args)
        super().__init__(*args)

    def check_values(self, args):
        if not all(map(lambda x: type(x) == int, args)):
            raise ValueError('координаты должны быть целыми числами')

v1 = VectorInt(1, 2, 3)
v2 = Vector(3, 4, 5)
v = v1 + v2 # формируется новый вектор (объект класса Vector) с соответствующими координатами
v = v1 - v2 # формируется новый вектор (объект класса Vector) с соответствующими координатами
print()