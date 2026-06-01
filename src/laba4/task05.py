import numpy as np
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4


class DecomposeTaskScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.6, color="cyan", edge_color="blue", line_width=2.0)
        self.cube.show_local_frame()
        self["cube"] = self.cube


if __name__ == '__main__':
    M_affine = np.array([
        [0, -2, 0, 10],
        [1, 0, 0, -5],
        [0, 0, 1.5, 3],
        [0, 0, 0, 1]
    ], dtype=float)

    t_x, t_y, t_z = M_affine[0, 3], M_affine[1, 3], M_affine[2, 3]
    print(f"T = ({t_x}, {t_y}, {t_z})")

    c1 = M_affine[:3, 0]
    c2 = M_affine[:3, 1]
    c3 = M_affine[:3, 2]

    s_x = np.linalg.norm(c1)
    s_y = np.linalg.norm(c2)
    s_z = np.linalg.norm(c3)
    print(f"S = ({s_x}, {s_y}, {s_z})")

    R3x3 = np.column_stack((c1 / s_x, c2 / s_y, c3 / s_z))

    tr = np.trace(R3x3)
    S_q = 2.0 * np.sqrt(tr + 1.0)
    w = 0.25 * S_q
    x = (R3x3[2, 1] - R3x3[1, 2]) / S_q
    y = (R3x3[0, 2] - R3x3[2, 0]) / S_q
    z = (R3x3[1, 0] - R3x3[0, 1]) / S_q

    print(f"q = ({w:.3f}, {x:.3f}, {y:.3f}, {z:.3f})")

    scene = DecomposeTaskScene(coordinate_rect=(-2, -6, 0, 12, 4, 5))

    M_final = Mat4x4()
    M_final.data = M_affine

    scene["cube"].transformation = M_final
    scene.show()