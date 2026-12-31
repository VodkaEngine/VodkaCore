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

class RGBA:
    def __init__(self, r: int, g: int, b: int, a: int):
        self.r, self.g, self.b, self.a = r/255, g/255, b/255, a/255

class Texture:
    def __init__(self, data, width, height, nrChannels, id):
        self.data = data
        self.width = width
        self.height = height
        self.nrChannels = nrChannels
        self.id = id

    def destroy(self):
        glDeleteTextures(1, [self.id])

class Obj:
    def __init__(self, vao, vbo, ebo, n, texCoords=[]):
        self.vao = vao
        self.vbo = vbo
        self.ebo = ebo
        self.n = n
        self.texture = RGBA(255, 0, 0, 255) # default
        #self.texCoords = texCoords

    def destroy(self):
        glDeleteVertexArrays(1, [self.vao])
        glDeleteBuffers(1, [self.vbo])
        if self.ebo is not None:
            glDeleteBuffers(1, [self.ebo])

    def setColor(self, r, g, b, a):
        self.texture = RGBA(r=r, g=g, b=b, a=a)

    def setTexture(self, texture: Texture):
        self.texture = texture

# ALIASES

TRIANGLES = GL_TRIANGLES
LINES = GL_LINES