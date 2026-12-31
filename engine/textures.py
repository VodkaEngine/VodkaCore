from PIL import Image
import numpy as np
import os
from OpenGL.GL import *

class Texture:
    def __init__(self, data, width, height, nrChannels):
        self.data = data
        self.width = width
        self.height = height
        self.nrChannels = nrChannels
        self.id = None

def load_texture(texture: str) -> Texture:
    image = Image.open(texture)
    width, height = image.size
    nrChannels = len(image.getbands())

    return Texture(
        np.array(image, dtype=np.uint8),
        width=width, height=height,
        nrChannels=nrChannels
    )