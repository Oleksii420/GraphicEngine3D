import numpy as np
from src.engine.animation.TrsTransformationAnimation import TrsTransformationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4


class MatrixToQuatScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.6, color="cyan", edge_color="blue", line_width=2.0)
        self.cube.show_local_frame()
        self["cube"] = self.cube


if __name__ == '__main__':
    R3x3 = np.array([
        [0, -1, 0],
        [1, 0, 0],
        [0, 0, 1]
    ], dtype=float)

    tr = np.trace(R3x3)

    if tr > 0:
        S = 2.0 * np.sqrt(tr + 1.0)
        w = 0.25 * S
        x = (R3x3[2, 1] - R3x3[1, 2]) / S
        y = (R3x3[0, 2] - R3x3[2, 0]) / S
        z = (R3x3[1, 0] - R3x3[0, 1]) / S

        print(f"w = {w:.3f}")
        print(f"x = {x:.3f}")
        print(f"y = {y:.3f}")
        print(f"z = {z:.3f}")

    R4x4 = np.eye(4)
    R4x4[:3, :3] = R3x3

    scene = MatrixToQuatScene(coordinate_rect=(-2, -2, -2, 3, 3, 3))

    M_final = Mat4x4()
    M_final.data = R4x4

    anim = TrsTransformationAnimation(
        end=M_final,
        frames=60,
        channel="cube"
    )

    scene.add_animation(anim)
    scene.show()