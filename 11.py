class Stack:
    def __init__(self):
        self.top = None

    def __add__(self, other):
        self.push_back(other)
        return self

    def __mul__(self, other):
        for i in other:
            self.push_back(StackObj(i))
        return self

    def push_back(self, obj):
        if self.top is None:
            self.top = obj
            return
        node = self.top
        while node.next:
            node = node.next
        node.next = obj

    def pop_back(self):
        if self.top is None:
            return
        if self.top.next is None:
            self.top = None
            return
        node = self.top
        while node.next.next:
            node = node.next
        node.next = None


class StackObj:
    def __init__(self, data, next=None):
        self.__data = data
        self.__next = next

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, value):
        self.__data = value

    @property
    def next(self):
        return self.__next

    @next.setter
    def next(self, value):
        self.__next = value

st = Stack()
obj1 = StackObj(1)
obj2 = StackObj(2)
obj3 = StackObj(3)
# st.push_back(obj1)
# st.push_back(obj2)
# st.pop_back()
# st.pop_back()
# # добавление нового объекта класса StackObj в конец односвязного списка st
st = st + obj1
st += obj2

# добавление нескольких объектов в конец односвязного списка
st = st * ['data_1', 'data_2', 'data_N']
st *= ['data_1', 'data_2', 'data_N']
print()
