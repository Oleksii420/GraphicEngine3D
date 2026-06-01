import numpy as np
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4


class GimbalLockProofScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cube1 = Cube(alpha=0.6, color="cyan", edge_color="blue", line_width=2.0)
        self.cube1.show_local_frame()
        self["cube1"] = self.cube1

        self.cube2 = Cube(alpha=0.6, color="magenta", edge_color="red", line_style="-.")
        self.cube2.show_local_frame()
        self["cube2"] = self.cube2


if __name__ == '__main__':
    a1, b1, g1 = np.radians(40), np.radians(90), np.radians(10)
    M1_x = Mat4x4.rotation_x(a1)
    M1_y = Mat4x4.rotation_y(b1)
    M1_z = Mat4x4.rotation_z(g1)
    M1 = M1_z * M1_y * M1_x

    a2, b2, g2 = np.radians(80), np.radians(90), np.radians(50)
    M2_x = Mat4x4.rotation_x(a2)
    M2_y = Mat4x4.rotation_y(b2)
    M2_z = Mat4x4.rotation_z(g2)
    M2 = M2_z * M2_y * M2_x

    print("Matrix 1 (a=40, b=90, g=10):")
    for row in M1.data:
        print(f"[{row[0]:6.3f}, {row[1]:6.3f}, {row[2]:6.3f}, {row[3]:6.3f}]")

    print("\nMatrix 2 (a=80, b=90, g=50):")
    for row in M2.data:
        print(f"[{row[0]:6.3f}, {row[1]:6.3f}, {row[2]:6.3f}, {row[3]:6.3f}]")

    scene = GimbalLockProofScene(coordinate_rect=(-2, -2, -2, 3, 3, 3))
    scene["cube1"].transformation = M1
    scene["cube2"].transformation = M2

    scene.show()