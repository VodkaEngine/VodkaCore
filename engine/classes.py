class Vertex3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"Vertex3D({self.x}, {self.y}, {self.z})"

class Vertex2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vertex2D({self.x}, {self.y})"

class Obj:
    def __init__(self, vao, vbo, ebo, n_indices):
        self.vao = vao
        self.vbo = vbo
        self.ebo = ebo
        self.n_indices = n_indices