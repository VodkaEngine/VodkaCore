import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

import pygame
#from OpenGL.GL import glClear, glClearColor, GL_COLOR_BUFFER_BIT, GL_DEPTH_BUFFER_BIT
from OpenGL.GL import *
from .classes import *
from .textures import *
import math
import numpy as np

def create_shader_program():
    vertex_shader_source = """
#version 330 core

layout (location = 0) in vec3 aPos;
layout (location = 1) in vec2 aTexCoord;

uniform float width;
uniform float height;

out vec2 TexCoord;

void main() {
    gl_Position = vec4(aPos.x * height / width, aPos.y, aPos.z, 1.0);
    TexCoord = aTexCoord;
}"""

    fragment_shader_source = """
#version 330 core

out vec4 FragColor;
uniform vec4 shaderColor;

uniform bool texturePresence;
uniform sampler2D Texture;

in vec2 TexCoord;

void main()
{
    // FragColor = vec4(1.0, 1.0, 1.0, 1.0);
    if (texturePresence)
    {
        FragColor = texture(Texture, TexCoord);
    }
    else
    {
        FragColor = shaderColor;
    }
}
    """

    vertex_shader = glCreateShader(GL_VERTEX_SHADER)
    glShaderSource(vertex_shader, vertex_shader_source)
    glCompileShader(vertex_shader)

    if not glGetShaderiv(vertex_shader, GL_COMPILE_STATUS):
        raise RuntimeError(glGetShaderInfoLog(vertex_shader))

    fragment_shader = glCreateShader(GL_FRAGMENT_SHADER)
    glShaderSource(fragment_shader, fragment_shader_source)
    glCompileShader(fragment_shader)

    if not glGetShaderiv(fragment_shader, GL_COMPILE_STATUS):
        raise RuntimeError(glGetShaderInfoLog(fragment_shader))

    program = glCreateProgram()

    glAttachShader(program, vertex_shader)
    glAttachShader(program, fragment_shader)
    glLinkProgram(program)

    if not glGetProgramiv(program, GL_LINK_STATUS):
        raise RuntimeError(glGetProgramInfoLog(program))

    glDeleteShader(vertex_shader)
    glDeleteShader(fragment_shader)

    return program

class Engine:
    def __init__(self, resolution: Vertex2D, fps_cap=60):
        self.running = True
        self.clock = pygame.time.Clock()
        self.fps = fps_cap
        self.screen = None
        self.SCREEN_W = resolution.x
        self.SCREEN_H = resolution.y
        self.TITLE = "Vodka"
        self.BG_COLOR = (0.1, 0.1, 0.1, 1)
        self.Objects = []
        self.Textures = []

    def init(self):
        pygame.init()

        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 3)
        pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 3)
        #pygame.display.gl_get_attribute(pygame.GL_CONTEXT_PROFILE_MASK)
        pygame.display.gl_set_attribute(
            pygame.GL_CONTEXT_PROFILE_MASK,
            pygame.GL_CONTEXT_PROFILE_CORE
        )
        pygame.display.gl_set_attribute(pygame.GL_DEPTH_SIZE, 24)

        self.screen = pygame.display.set_mode((self.SCREEN_W, self.SCREEN_H), pygame.OPENGL | pygame.DOUBLEBUF)
        pygame.display.set_caption(self.TITLE)

        glClearColor(*self.BG_COLOR)
        glEnable(GL_DEPTH_TEST)

        glEnable(GL_BLEND)

        glBlendFunc(
            GL_SRC_ALPHA,
            GL_ONE_MINUS_SRC_ALPHA
        )
        
        self.shader_program = create_shader_program()
        glUseProgram(self.shader_program)
        glUniform1f(
            glGetUniformLocation(self.shader_program, "width"),
            self.SCREEN_W
        )
        glUniform1f(
            glGetUniformLocation(self.shader_program, "height"),
            self.SCREEN_H
        )

    def setColor(self, r, g, b, a):
        self.BG_COLOR = (r / 255, g / 255, b / 255, a / 255)
        glClearColor(*self.BG_COLOR)

    def changeResolution(self, w: float | int, h: float | int):
        self.SCREEN_W = float(w)
        self.SCREEN_H = float(h)
        pygame.display.set_mode((self.SCREEN_W, self.SCREEN_H), pygame.OPENGL | pygame.DOUBLEBUF)
        glViewport(0, 0, int(self.SCREEN_W), int(self.SCREEN_H))
        glUseProgram(self.shader_program)
        glUniform1f(
            glGetUniformLocation(self.shader_program, "width"),
            self.SCREEN_W
        )
        glUniform1f(
            glGetUniformLocation(self.shader_program, "height"),
            self.SCREEN_H
        )

    def render(self, obj: Obj, mode=TRIANGLES) -> None:
        glUseProgram(self.shader_program)
        glBindVertexArray(obj.vao)

        if type(obj.texture) == RGBA:
            glUniform1i(
                glGetUniformLocation(self.shader_program, "texturePresence"),
                0
            )
            glUniform4f(
                glGetUniformLocation(self.shader_program, "shaderColor"),
                obj.texture.r, obj.texture.g, obj.texture.b, obj.texture.a
            )
        else: # type(obj.texture) == Texture
            glUniform1i(
                glGetUniformLocation(self.shader_program, "texturePresence"),
                1
            )

            glActiveTexture(GL_TEXTURE0)
            glBindTexture(GL_TEXTURE_2D, obj.texture.id)
            
            glUniform1i(
                glGetUniformLocation(self.shader_program, "Texture"),
                0 # GLTEXTURE0
            )
        
        if obj.ebo is None:
            glDrawArrays(mode, 0, obj.n)
        else:
            glDrawElements(mode, obj.n, GL_UNSIGNED_INT, None)

    def registerObject(self, obj: Obj) -> None:
        if obj in self.Objects:
            return
        
        self.Objects.append(obj)

    def registerTexture(self, texture: Texture) -> None:
        if texture in self.Textures: return
        self.Textures.append(texture)

    def wmain(self, func):
        def wrapper(*args, **kwargs):
            glViewport(0,0,int(self.SCREEN_W), int(self.SCREEN_H))
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                        break

                glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
                #glClearColor(*self.BG_COLOR)

                for o in self.Objects:
                    self.render(o)

                func(*args, **kwargs)

                pygame.display.flip()
                self.clock.tick(self.fps)
            for o in self.Objects:
                o.destroy()
            for t in self.Textures:
                t.destroy()
            glDeleteProgram(self.shader_program)
            pygame.quit()
        return wrapper