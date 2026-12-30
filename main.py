# main
from engine.core import *

w = Engine()
w.init()

@w.wmain
def main():
    w.setColor(91, 130, 94, 255)
    
main()