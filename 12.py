class MaxPooling:
    def __init__(self, step=(2, 2), size=(2, 2)):
        self.step = step
        self.size = size

    def __call__(self, matrix):
        if not self.is_rectangular(matrix):
            raise ValueError("Неверный формат для первого параметра matrix.")
        return self.process_matrix(matrix)

    def process_matrix(self, matrix):
        if self.is_unit(matrix):
            return matrix
        x = self.proc_amount_matrix_iteration(matrix[0], 0)
        y = self.proc_amount_matrix_iteration(matrix, 1)
        i, j = 0, 0
        res_mtrx = []
        for _ in range(x):
            cur_lst = []
            row_pole = matrix[i:i + self.size[0]]
            for __ in range(y):
                pole = [i[j:j + self.size[0]] for i in row_pole]
                cur_lst.append(max([j for i in pole for j in i]))
                j += self.step[1]
            res_mtrx.append(cur_lst)
            i += self.step[0]
            j = 0
        return res_mtrx

    def proc_amount_matrix_iteration(self, lst, coord):
        if not len(lst) > self.size[coord]:
            return 0
        path = self.size[coord]
        it = 1
        for i in range(len(lst)):
            if len(lst) >= path + self.step[coord]:
                path += self.step[coord]
                it += 1
            else:
                break
        return it

    @staticmethod
    def is_unit(matrix):
        return len(matrix) == 1 and len(matrix[0]) == 1

    @staticmethod
    def is_rectangular(matrix):
        mtrx_row = matrix[0]
        for i in matrix:
            if len(mtrx_row) != len(i):
                return False
            if not all(map(lambda x: type(x) in (int, float), i)):
                return False
        return True


mp = MaxPooling(step=(2, 2), size=(2,2))
m1 = [[1, 10, 10], [5, 10, 0], [0, 1, 2]]
m2 = [[1, 10, 10, 12], [5, 10, 0, -5], [0, 1, 2, 300], [40, -100, 0, 54.5]]
res1 = mp(m1)
res2 = mp(m2)
print(res1)
print(res2)
print()