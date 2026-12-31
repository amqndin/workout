import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from make_planes import plane_image

plane_image("transverse")
print("saved transverse-plane.png")
