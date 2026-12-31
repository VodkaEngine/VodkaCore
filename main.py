# main
from engine.core import *
from engine.objects import *
from engine.textures import *
import math

w = Engine(Vertex2D(1024, 728))
w.init()

"""obj = tri(
    Vertex3D(-0.5, -0.5 * float(math.sqrt(3)) / 3, 0),
    Vertex3D(0.5, -0.5 * float(math.sqrt(3)) / 3, 0),
    Vertex3D(0, 0.5 * float(math.sqrt(3)) * 2 / 3, 0)
)"""
obj = square(
    Vertex3D(-0.5, -0.5, 0),
    Vertex3D(0.5, -0.5, 0),
    Vertex3D(0.5, 0.5, 0),
    Vertex3D(-0.5, 0.5, 0)
)
w.registerObject(obj)

texture = load_texture("crate.jpg")
obj.setTexture(texture=texture)

@w.wmain
def main():
    w.setColor(91, 130, 94, 255)

    """intensity = math.sin(pygame.time.get_ticks() / 1000) / 2 + 0.5
    if intensity == 0: intensity += 0.5
    obj.setColor(intensity * 255, intensity * 255, intensity * 255, 255)"""

main()