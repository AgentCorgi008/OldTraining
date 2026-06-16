class NewList:
    def __init__(self, lst=None):
        if lst is None:
            lst = []
        self.lst = lst

    def __sub__(self, other):
        if type(other) == NewList:
            other = other.lst
        if len(self.lst) < len(other):
            lst = other.copy()
            sub_lst = self.lst.copy()
        else:
            lst = self.lst.copy()
            sub_lst = other.copy()
        i = 0
        while i != len(sub_lst):
            sub_elm = sub_lst[i]
            lst_indx = 0
            counter = 0
            while True:
                try:
                    lst_indx = lst.index(sub_elm, lst_indx)
                    lst_elm = lst[lst_indx]
                    counter += 1
                except ValueError:
                    break
                if (sub_elm, type(sub_elm)) == (lst_elm, type(lst_elm)):
                    lst.pop(lst_indx)
                    break
                if lst.count(lst_elm) == counter:
                    break
                lst_indx = lst_indx + 1
            i += 1
        return NewList(lst)

    def __rsub__(self, other):
        return self - other

    def __isub__(self, other):
        lst = self.lst - other
        self.lst = lst.lst
        return self

    def get_list(self):
        return self.lst

lst1 = NewList([1, 2, -4, 6, 10, 11, 15, False, True])
lst2 = NewList([0, 1, 2, 3, True])
res_1 = lst1 - lst2 # NewList: [-4, 6, 10, 11, 15, False]
lst1 -= lst2 # NewList: [-4, 6, 10, 11, 15, False]
res_2 = lst2 - [0, True] # NewList: [1, 2, 3]
res_3 = [1, 2, 3, 4.5] - res_2 # NewList: [4.5]
a = NewList([2, 3])
res_4 = [1, 2, 2, 3] - a # NewList: [1, 2]