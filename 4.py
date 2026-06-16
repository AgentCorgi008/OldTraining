class Stack:
    def __init__(self):
        self.top = None

    def push(self, obj):
        if self.top is None:
            self.top = obj
            return
        current = self.top
        while current.next:
            current = current.next
        current.next = obj

    def pop(self):
        prev = None
        current = self.top
        while current.next:
            prev = current
            current = current.next
        if not prev:
            self.top = None
        else:
            prev.next = None

    def get_data(self):
        res = []
        node = self.top
        while not node is None:
            res.append(node.data)
            node = node.next
        return res

class StackObj:
    def __init__(self, data):
        self.__data = data
        self.__next = None

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, data):
        self.__data = data

    @property
    def next(self):
        return self.__next

    @next.setter
    def next(self, next):
        if type(next) == type(self) or next is None:
            self.__next = next

st = Stack()
st.push(StackObj("obj1"))
st.push(StackObj("obj2"))
st.push(StackObj("obj3"))
st.pop()
res = st.get_data()    # ['obj1', 'obj2']
print(res)
