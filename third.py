class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_obj(self, obj):
        if self.head is None:
            self.head = self.tail = obj
            self.head.set_prev(None)
            self.head.set_next(None)
        else:
            obj.set_next(None)
            obj.set_prev(self.tail)
            self.tail.set_next(obj)
            self.tail = obj

    def remove_obj(self):
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.get_prev()
            self.tail.set_next(None)

    def get_data(self):
        result = []
        node = self.head
        while node is not None:
            result.append(node.get_data())
            node = node.get_next()
        return result


class ObjList:
    def __init__(self, data, prev=None, next=None):
        self.__data = data
        self.__prev = prev
        self.__next = next

    def set_next(self, obj):
        self.__next = obj

    def set_prev(self, obj):
        self.__prev = obj

    def set_data(self, data):
        self.__data = data

    def get_next(self):
        return self.__next

    def get_prev(self):
        return self.__prev

    def get_data(self):
        return self.__data


lst = LinkedList()
lst.add_obj(ObjList("данные 1"))
lst.add_obj(ObjList("данные 2"))
lst.add_obj(ObjList("данные 3"))
lst.add_obj(ObjList("данные 3"))
lst.add_obj(ObjList("данные 3"))
lst.add_obj(ObjList("данные 3"))
lst.remove_obj()
res = lst.get_data()    # ['данные 1', 'данные 2', 'данные 3']
print(res)
