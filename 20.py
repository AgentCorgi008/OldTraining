class Stack:
    def __init__(self):
        self.top = None
        self.length = 0

    def __iter__(self):
        self.iter_count = 0
        return self

    def __next__(self):
        if self.iter_count != len(self):
            self.iter_count += 1
            return self.get_node(self.iter_count - 1)
        else:
            raise StopIteration

    def __len__(self):
        return self.length

    def __getitem__(self, item):
        self.valid_index(item)
        return self.get_node(item).data

    def __setitem__(self, key, value):
        self.valid_index(key)
        self.get_node(key).data = value

    def valid_index(self, index):
        if type(index) != int or not 0 <= index <= len(self):
            raise IndexError('неверный индекс')

    def get_node(self, index):
        node = self.top
        while index:
            node = node.next
            index -= 1
        return node

    def push_back(self, obj):
        if len(self) == 0:
            self.top = obj
            self.length += 1
            return
        cur_obj = self.top
        while cur_obj.next:
            cur_obj = cur_obj.next
        cur_obj.next = obj
        self.length += 1

    def push_front(self, obj):
        if len(self) == 0:
            self.top = obj
            self.length += 1
            return
        obj.next = self.top
        self.top = obj
        self.length += 1


class StackObj:
    def __init__(self, data):
        self.data = data
        self.next = None

st = Stack()
s1 = StackObj('1')
s2 = StackObj('2')
s3 = StackObj('3')
st.push_front(s1)
st.push_back(s2)
st.push_front(s3)
print()
