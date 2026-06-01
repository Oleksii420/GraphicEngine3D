import numpy as np
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4


class QuaternionTaskScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.6, color="cyan", edge_color="blue", line_width=2.0)
        self.cube.show_local_frame()
        self["cube"] = self.cube


if __name__ == '__main__':
    theta = np.radians(60)
    half_theta = theta / 2
    u = np.array([1, 1, 1]) / np.sqrt(3)

    w = np.cos(half_theta)
    x = u[0] * np.sin(half_theta)
    y = u[1] * np.sin(half_theta)
    z = u[2] * np.sin(half_theta)

    print(f"w = {w:.3f}\nx = {x:.3f}\ny = {y:.3f}\nz = {z:.3f}\n")

    norm = np.sqrt(w ** 2 + x ** 2 + y ** 2 + z ** 2)
    print(f"|q| = {norm:.3f}\n")

    R_matrix = [
        [1 - 2 * y ** 2 - 2 * z ** 2, 2 * x * y - 2 * w * z, 2 * x * z + 2 * w * y, 0],
        [2 * x * y + 2 * w * z, 1 - 2 * x ** 2 - 2 * z ** 2, 2 * y * z - 2 * w * x, 0],
        [2 * x * z - 2 * w * y, 2 * y * z + 2 * w * x, 1 - 2 * x ** 2 - 2 * y ** 2, 0],
        [0, 0, 0, 1]
    ]

    for row in R_matrix:
        print(f"[{row[0]:6.3f}, {row[1]:6.3f}, {row[2]:6.3f}, {row[3]:6.3f}]")

    scene = QuaternionTaskScene(coordinate_rect=(-2, -2, -2, 3, 3, 3))

    M_final = Mat4x4()
    M_final.data = R_matrix

    scene["cube"].transformation = M_final
    scene.show()