from math import sqrt


class DescrTriangle:

    def __set_name__(self, owner, name):
        self.name = "__" + name

    def __get__(self, instance, owner):
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if self.is_validate(value):
            setattr(instance, self.name, value)

    @staticmethod
    def is_validate(num):
        if type(num) in (int, float) and num > 0:
            return True
        else:
            raise ValueError("длины сторон треугольника должны быть положительными числами")


class Triangle:
    a = DescrTriangle()
    b = DescrTriangle()
    c = DescrTriangle()

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
        self.is_triangle()

    def is_triangle(self):
        if self.a < self.b + self.c and self.b < self.a+self.c and self.c < self.a + self.b:
            return
        else:
            raise ValueError("с указанными длинами нельзя образовать треугольник")

    def __len__(self):
        return int(self.a + self.b + self.c)

    def __call__(self):
        p = len(self) / 2
        return sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))
