class Note:
    __names = ('до', 'ре', 'ми', 'фа', 'соль', 'ля', 'си')
    __tons = (-1, 0, 1)

    def __init__(self, name, ton=0):
        self.__valid_name(name)
        self.__valid_ton(ton)
        self._name = name
        self._ton = ton

    def __setattr__(self, key, value):
        if key == '_name':
            self.__valid_name(value)
        if key == '_ton':
            self.__valid_ton(value)
        super().__setattr__(key, value)

    @classmethod
    def __valid_name(cls, value):
        if value not in cls.__names:
            raise ValueError('недопустимое значение аргумента')

    @classmethod
    def __valid_ton(cls, value):
        if type(value) != int or value not in cls.__tons:
            raise ValueError('недопустимое значение аргумента')


class Notes:
    __instance = None
    __filled = False
    __slots__ = ('_do', '_re', '_mi', '_fa', '_solt', '_la', '_si')

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self):
        if not self.__filled:
            self._do = Note('до')
            self._re = Note("ре")
            self._mi = Note("ми")
            self._fa = Note("фа")
            self._solt = Note("соль")
            self._la = Note("ля")
            self._si = Note("си")

    def __getitem__(self, item):
        self.__valid_index(item)
        return self.__getattribute__(self.__slots__[item])

    @staticmethod
    def __valid_index(index):
        if type(index) != int or not 0 <= index <= 6:
            raise IndexError('недопустимый индекс')

    @classmethod
    def __fill(cls):
        cls.__filled = True


notes = Notes()
print(isinstance(notes[0], Note))
