class Box:
    def __init__(self, name, max_weight):
        self._name = name
        self._max_weight = max_weight
        self._things = []

    @property
    def things(self):
        return self._things

    @things.setter
    def things(self, lst):
        self._things = lst

    @property
    def total_weight(self):
        return sum(x[1] for x in self._things)

    def add_thing(self, obj):
        self.is_valid_weight(obj[1])
        self._things.append(obj)

    def is_valid_weight(self, weight):
        if self.total_weight + weight > self._max_weight:
            raise ValueError('превышен суммарный вес вещей')


class BoxDefender:
    def __init__(self, box):
        self._box = box

    def __enter__(self):
        self._things = self._box.things[:]
        return self._box

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self._box.things = self._things[:]
        return False
