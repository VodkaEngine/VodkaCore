from OpenGL.GL import *
from .classes import *
import math
import numpy as np

def tri(v1: Vertex3D, v2: Vertex3D, v3: Vertex3D) -> Obj:
    vertices = np.array([
        v1.x, v1.y, v1.z, # Lower left corner
        v2.x, v2.y, v2.z, # Lower right corner
        v3.x, v3.y, v3.z # top corner
    ], dtype=np.float32)

    indices = np.array([
        0, 1, 2
    ], dtype=np.uint32)

    vao = glGenVertexArrays(1)
    glBindVertexArray(vao)

    vbo = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

    ebo = glGenBuffers(1)
    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, ebo)
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, indices.nbytes, indices, GL_STATIC_DRAW)

    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 3 * vertices.itemsize, None)
    glEnableVertexAttribArray(0) # index

    glBindBuffer(GL_ARRAY_BUFFER, 0)
    glBindVertexArray(0)

    return Obj(vao, vbo, ebo, 3)

def square(v1: Vertex3D, v2: Vertex3D, v3: Vertex3D, v4: Vertex3D) -> Obj:
    vertices = np.array([
        v1.x, v1.y, v1.z,
        v2.x, v2.y, v2.z,
        v3.x, v3.y, v3.z,
        v4.x, v4.y, v4.z
    ], dtype=np.float32)

    indices = np.array([
        0, 1, 2,
        2, 3, 0
    ], dtype=np.uint32)

    vao = glGenVertexArrays(1)
    glBindVertexArray(vao)

    vbo = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

    ebo = glGenBuffers(1)
    glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, ebo)
    glBufferData(GL_ELEMENT_ARRAY_BUFFER, indices.nbytes, indices, GL_STATIC_DRAW)

    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 3 * vertices.itemsize, None)
    glEnableVertexAttribArray(0) # index

    glBindBuffer(GL_ARRAY_BUFFER, 0)
    glBindVertexArray(0)

    return Obj(vao, vbo, ebo, len(indices))