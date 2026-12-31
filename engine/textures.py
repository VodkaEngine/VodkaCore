from PIL import Image
import numpy as np
import os
from OpenGL.GL import *
from .classes import *

def load_texture(texture: str) -> Texture:
    image = Image.open(texture)
    width, height = image.size
    nrChannels = len(image.getbands())

    tex_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, tex_id)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT);	
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);

    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, width, height, 0, GL_RGB, GL_UNSIGNED_BYTE, image.tobytes());
    glGenerateMipmap(GL_TEXTURE_2D);

    return Texture(
        np.array(image, dtype=np.uint8),
        width=width, height=height,
        nrChannels=nrChannels,
        id=tex_id
    )