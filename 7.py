class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_obj(self, obj):
        if self.head is None and self.tail is None:
            self.head = obj
            self.tail = obj
            return
        cur_obj = self.tail
        self.tail = obj
        self.tail.prev = cur_obj
        cur_obj.next = self.tail

    def remove_obj(self, indx):
        if indx == 0:
            self.head = self.head.next
            self.head.prev = None
            return
        if indx == self.__len__() - 1:
            self.tail = self.tail.prev
            self.tail.next = None
            return
        obj = self.head
        for i in range(indx + 1):
            obj = obj.next
        obj.next = obj.prev
        obj.prev.next = obj.next

    def __len__(self):
        obj = self.head
        counter = 0
        while obj is not None:
            obj = obj.next
            counter += 1
        return counter

    def __call__(self, indx):
        obj = self.head
        for i in range(indx):
            obj = obj.next
        return obj.data


class ObjList:

    def __init__(self, data, prev=None, next=None):
        self.__data = data
        self.__prev = prev
        self.__next = next

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, value):
        self.__data = value

    @property
    def prev(self):
        return self.__prev

    @prev.setter
    def prev(self, value):
        self.__prev = value

    @property
    def next(self):
        return self.__next

    @next.setter
    def next(self, value):
        self.__next = value

linked_lst = LinkedList()
linked_lst.add_obj(ObjList("Sergey"))
linked_lst.add_obj(ObjList("Balakirev"))
linked_lst.add_obj(ObjList("Python"))
linked_lst.remove_obj(2)
linked_lst.add_obj(ObjList("Python ООП"))
n = len(linked_lst)  # n = 3
s = linked_lst(1) # s = Balakirev