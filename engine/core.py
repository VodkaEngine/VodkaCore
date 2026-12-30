import pygame
#from OpenGL.GL import glClear, glClearColor, GL_COLOR_BUFFER_BIT, GL_DEPTH_BUFFER_BIT
from OpenGL.GL import *
from .classes import *
import math
import numpy as np

def create_shader_program():
    vertex_shader_source = """
#version 330 core

layout (location = 0) in vec3 aPos;

void main() {
    gl_Position = vec4(aPos.x, aPos.y, aPos.z, 1.0);
}"""

    fragment_shader_source = """
#version 330 core

out vec4 FragColor;

void main()
{
    FragColor = vec4(1.0, 1.0, 1.0, 1.0);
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
    def __init__(self, fps_cap=60):
        self.running = True
        self.clock = pygame.time.Clock()
        self.fps = fps_cap
        self.screen = None
        self.SCREEN_H = 1920
        self.SCREEN_W = 1080
        self.TITLE = "Neutron"
        self.BG_COLOR = (0.1, 0.1, 0.1, 1)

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

        self.screen = pygame.display.set_mode((self.SCREEN_H, self.SCREEN_W), pygame.OPENGL | pygame.DOUBLEBUF)
        pygame.display.set_caption(self.TITLE)

        glClearColor(*self.BG_COLOR)
        glEnable(GL_DEPTH_TEST)
        
        self.shader_program = create_shader_program()

    def setColor(self, r, g, b, a):
        self.BG_COLOR = (r / 255, g / 255, b / 255, a / 255)
        glClearColor(*self.BG_COLOR)

    def wmain(self, func):
        def wrapper(*args, **kwargs):
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False

                glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
                #glClearColor(*self.BG_COLOR)

                func(*args, **kwargs)

                pygame.display.flip()
                self.clock.tick(self.fps)

            pygame.quit()
        return wrapper