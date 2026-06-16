class Vertex:
    def __init__(self):
        self._links = []

    @property
    def links(self):
        return self._links


class Link:
    def __init__(self, v1, v2):
        self._v1 = v1
        self._v2 = v2
        self._dist = 1
        self.__proc_link()

    def __eq__(self, other):
        return (self.v1, self.v2) == (other.v1, other.v2) or (self.v1, self.v2) == (other.v2, other.v1)

    def __repr__(self):
        return f"{str(self._v1)} - {str(self._v2)}"

    def __proc_link(self):
        self.v1.links.append(self)
        self.v2.links.append(self)

    @property
    def v1(self):
        return self._v1

    @property
    def v2(self):
        return self._v2

    @property
    def dist(self):
        return self._dist

    @dist.setter
    def dist(self, value):
        self._dist = value


class LinkedGraph:
    def __init__(self):
        self._links = []
        self._vertex = []

    def add_vertex(self, v):
        if v not in self._vertex:
            self._vertex.append(v)

    def add_link(self, l):
        if l not in self._links:
            self.check_link_vertex(l)
            self._links.append(l)

    def check_link_vertex(self, l):
        for v in (l.v1, l.v2):
            self.add_vertex(v)

    def dist_path(self, path):
        return sum([x.dist for x in path])

    def find_path(self, start_v, stop_v):
        self.start_v = start_v
        self.stop_v = stop_v
        return self.__next(start_v, None, [], [])

    def __next(self, current, link_prev, current_path, current_links):
        current_path += [current]
        if link_prev:
            current_links += [link_prev]

        if current == self.stop_v:
            return current_path, current_links

        len_path = -1
        best_path = []
        best_links = []
        for link in current.links:
            path = []
            links = []
            if link.v1 not in current_path:
                path, links = self.__next(link.v1, link, current_path[:], current_links[:])
            elif link.v2 not in current_path:
                path, links = self.__next(link.v2, link, current_path[:], current_links[:])

            if self.stop_v in path and (len_path > self.dist_path(links) or len_path == -1):
                len_path = self.dist_path(links)
                best_path = path[:]
                best_links = links[:]

        return best_path, best_links

class Station(Vertex):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return self.__str__()


class LinkMetro(Link):
    def __init__(self, v1, v2, dist):
        super().__init__(v1, v2)
        self._dist = dist


map_metro = LinkedGraph()
v1 = Station("Сретенский бульвар")
v2 = Station("Тургеневская")
v3 = Station("Чистые пруды")
v4 = Station("Лубянка")
v5 = Station("Кузнецкий мост")
v6 = Station("Китай-город 1")
v7 = Station("Китай-город 2")

map_metro.add_link(LinkMetro(v1, v2, 1))
map_metro.add_link(LinkMetro(v2, v3, 1))
map_metro.add_link(LinkMetro(v1, v3, 1))

map_metro.add_link(LinkMetro(v4, v5, 1))
map_metro.add_link(LinkMetro(v6, v7, 1))

map_metro.add_link(LinkMetro(v2, v7, 5))
map_metro.add_link(LinkMetro(v3, v4, 3))
map_metro.add_link(LinkMetro(v5, v6, 3))

print(len(map_metro._links))
print(len(map_metro._vertex))
path = map_metro.find_path(v1, v6)  # от сретенского бульвара до китай-город 1
print(path[0])    # [Сретенский бульвар, Тургеневская, Китай-город 2, Китай-город 1]
print(sum([x.dist for x in path[1]]))  # 7