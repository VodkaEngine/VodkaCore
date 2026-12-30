# main
from engine.core import *
from engine.objects import *
import math

w = Engine()
w.init()

@w.wmain
def main():
    w.setColor(91, 130, 94, 255)
    obj = tri(
        Vertex3D(-0.5, -0.5 * float(math.sqrt(3)) / 3, 0),
        Vertex3D(0.5, -0.5 * float(math.sqrt(3)) / 3, 0),
        Vertex3D(0, 0.5 * float(math.sqrt(3)) * 2 / 3, 0)
    )
    w.render(obj)

    """obj = square(
        Vertex3D(-0.5, -0.5, 0),
        Vertex3D(0.5, -0.5, 0),
        Vertex3D(0.5, 0.5, 0),
        Vertex3D(-0.5, 0.5, 0)
    )
    w.render(obj)"""

main()