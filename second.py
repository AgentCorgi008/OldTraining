class Server:
    amount = 0

    def __new__(cls):
        cls.amount += 1
        return super().__new__(cls)

    def __init__(self):
        self.ip = self.amount
        self.connect = None
        self.buffer = []

    def send_data(self, data):
        if self.connect is not None:
            self.connect.buffer.append(data)

    def get_data(self):
        if self.buffer:
            buf = self.buffer
        else:
            buf = []
        self.buffer = []
        return buf

    def get_ip(self):
        return self.ip


class Router:
    def __init__(self):
        self.servers = {}
        self.buffer = []

    def link(self, server):
        self.servers[server.ip] = server
        server.connect = self

    def unlink(self, server):
        del self.servers[server.ip]
        server.connect = None

    def send_data(self):
        for msg in self.buffer:
            if msg.ip in self.servers:
                self.servers[msg.ip].buffer.append(msg)
        self.buffer = []

class Data:
    def __init__(self, data, ip):
        self.data = data
        self.ip = ip


router = Router()
sv_from = Server()
router.link(sv_from)
router.link(Server())
router.link(Server())
sv_to = Server()
router.link(sv_to)
sv_from.send_data(Data("Hello", sv_to.get_ip()))
router.send_data()
sv_to.send_data(Data("Hi", sv_from.get_ip()))
router.send_data()
msg_lst_from = sv_from.get_data()
msg_lst_to = sv_to.get_data()
print(msg_lst_from[0].data)
print(msg_lst_to[0].data)
print(sv_to.ip)
