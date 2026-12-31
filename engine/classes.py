from OpenGL.GL import *
from dataclasses import dataclass

@dataclass(frozen=True)
class Vertex3D:
    x: float
    y: float
    z: float

@dataclass(frozen=True)
class Vertex2D:
    x: float
    y: float

class Obj:
    def __init__(self, vao, vbo, ebo, n):
        self.vao = vao
        self.vbo = vbo
        self.ebo = ebo
        self.n = n
        self.color = (1.0, 1.0, 1.0, 1.0) # default

    def destroy(self):
        glDeleteVertexArrays(1, [self.vao])
        glDeleteBuffers(1, [self.vbo])
        if self.ebo is not None:
            glDeleteBuffers(1, [self.ebo])

    def setColor(self, r, g, b, a):
        self.color = (r / 255, g / 255, b / 255, a / 255)

# ALIASES

TRIANGLES = GL_TRIANGLES
LINES = GL_LINES