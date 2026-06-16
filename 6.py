from math import sqrt


class PathLines:
    def __init__(self, *args):
        self.path = [LineTo(0, 0)]
        if len(args):
            for i in args:
                self.path.append(i)

    def add_line(self, line):
        self.path.append(line)

    def get_length(self):
        lst = []
        p = self.path
        for i in range(1, len(self.path)):
            cur_path = sqrt((p[i].x - p[i-1].x)**2 + (p[i].y - p[i-1].y)**2)
            lst.append(cur_path)
        return sum(lst)

    def get_path(self):
        return [i for i in self.path]


class LineTo:
    def __init__(self, x=0, y=0):
        self.__x = x
        self.__y = y

    @property
    def x(self):
        return self.__x

    @x.setter
    def x(self, x):
        self.__x = x

    @property
    def y(self):
        return self.__y

    @y.setter
    def y(self, y):
        self.__y = y


p = PathLines(LineTo(10, 20), LineTo(10, 30))
p.add_line(LineTo(20, -10))
dist = p.get_length()
print(dist)
