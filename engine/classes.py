from OpenGL.GL import *

class Vertex3D:
    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z

    def __repr__(self):
        return f"Vertex3D({self.x}, {self.y}, {self.z})"

class Vertex2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vertex2D({self.x}, {self.y})"

class Obj:
    def __init__(self, vao, vbo, ebo, n):
        self.vao = vao
        self.vbo = vbo
        self.ebo = ebo
        self.n = n

    def destroy(self):
        glDeleteVertexArrays(1, [self.vao])
        glDeleteBuffers(1, [self.vbo])
        if self.ebo is not None:
            glDeleteBuffers(1, [self.ebo])

# ALIASES

TRIANGLES = GL_TRIANGLES
LINES = GL_LINES