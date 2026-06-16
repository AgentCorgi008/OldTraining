class Matrix:
    def __init__(self, *args):
        if len(args) == 1:
            self.matrix = self.valid_matrix(args[0])
            self.rows = len(self.matrix)
            self.cols = len(self.matrix[0])
        else:
            self.rows = self.valid_int(args[0])
            self.cols = self.valid_int(args[1])
            self.fill_value = self.valid_num(args[2])
            self.matrix = [[self.fill_value for __ in range(self.cols)] for _ in range(self.rows)]

    def __getitem__(self, item):
        self.valid_index(item)
        return self.matrix[item[0]][item[1]]

    def __setitem__(self, key, value):
        self.valid_index(key)
        self.valid_num(value)
        self.matrix[key[0]][key[1]] = value

    def __add__(self, other):
        return self.__proc_matrix_operations(other, '+')

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        return self.__proc_matrix_operations(other, '-')

    def __rsub__(self, other):
        return self - other

    def __proc_matrix_operations(self, other, oper):
        if type(other) == Matrix:
            other = other.matrix
            self.valid_matrix(other)
            if self.rows == len(other) and self.cols == len(other[1]):
                mtrx = self.__proc_matrix_to_matrix(other, oper)
            else:
                raise ValueError('операции возможны только с матрицами равных размеров')
        else:
            mtrx = self.__proc_number_to_matrix(other, oper)
        return Matrix(mtrx)

    def __proc_matrix_to_matrix(self, matrix, oper):
        return [list(map(lambda x: eval(f"x[0] {oper} x[1]"), zip(self.matrix[row], matrix[row]))) for row in range(self.rows)]

    def __proc_number_to_matrix(self, number, oper):
        return [[eval(f"{j} {oper} {number}") for j in i] for i in self.matrix]

    @staticmethod
    def valid_matrix(mtrx):
        len_row = len(mtrx[0])
        for row in mtrx:
            if len(row) == len_row:
                for col in row:
                    if type(col) not in (int, float):
                        raise TypeError('список должен быть прямоугольным, состоящим из чисел')
            else:
                raise TypeError('список должен быть прямоугольным, состоящим из чисел')
        return mtrx

    @staticmethod
    def valid_int(value):
        if type(value) != int:
            raise TypeError('аргументы rows, cols - целые числа; fill_value - произвольное число')
        else:
            return value

    @staticmethod
    def valid_num(value):
        if type(value) not in (int, float):
            raise TypeError('аргументы rows, cols - целые числа; fill_value - произвольное число')
        else:
            return value

    def valid_index(self, index):
        i, j = index[0], index[1]
        i_check = type(i) != int or not 0 <= i <= self.rows
        j_check = type(j) != int or not 0 <= j <= self.cols
        if i_check or j_check:
            raise IndexError('неверный индекс')


mt1 = Matrix([[1, 2], [3, 4]])
mt2 = Matrix([[1, 2], [3, 4]])
res = mt1 - mt2
print()