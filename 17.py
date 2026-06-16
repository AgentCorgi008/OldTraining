class Stack:
    def __init__(self):
        self.top = None
        self.amount_obj = 0

    def __getitem__(self, item):
        if self.amount_obj == 0:
            return
        self.valid_index(item)
        return self.find_node(item)

    def __setitem__(self, key, value):
        if self.amount_obj == 0:
            return
        self.valid_index(key)
        cur_obj = self.find_node(key - 1)
        value.next = cur_obj.next.next
        cur_obj.next = value

    def find_node(self, indx):
        cur_obj = self.top
        for i in range(indx):
            cur_obj = cur_obj.next
        return cur_obj

    def valid_index(self, index):
        if type(index) != int or not 0 <= index < self.amount_obj:
            raise IndexError('неверный индекс')

    def push(self, obj):
        if self.top is None:
            self.top = obj
            self.amount_obj += 1
            return
        indx = self.amount_obj - 1
        self[indx].next = obj
        self.amount_obj += 1

    def pop(self):
        if self.top is None:
            return
        if self.top.next is None:
            self[0].next = None
            self.amount_obj -= 1
        indx = self.amount_obj - 2
        pop_obj = self[indx].next
        self[indx].next = None
        self.amount_obj -= 1
        return pop_obj


class StackObj:
    def __init__(self, data):
        self.data = data
        self.next = None

