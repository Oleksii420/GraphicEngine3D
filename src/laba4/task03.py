import numpy as np
from src.engine.animation.TrsTransformationAnimation import TrsTransformationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4


class AirplaneScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.airplane = Cube(alpha=0.6, color="yellow", edge_color="orange")
        self.airplane.show_local_frame()

        scale_init = Mat4x4.scale(2.0, 0.2, 1.0)
        self.airplane.transformation = scale_init

        self["airplane"] = self.airplane


if __name__ == '__main__':
    def quat_mult(q1, q2):
        w1, x1, y1, z1 = q1
        w2, x2, y2, z2 = q2
        return np.array([
            w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
            w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2
        ])


    qx = np.array([np.cos(np.radians(25)), np.sin(np.radians(25)), 0, 0])
    qy = np.array([np.cos(np.radians(45)), 0, np.sin(np.radians(45)), 0])
    qz = np.array([np.cos(np.radians(10)), 0, 0, np.sin(np.radians(10))])

    q_yx = quat_mult(qy, qx)
    q_final = quat_mult(qz, q_yx)

    w, x, y, z = q_final

    R_matrix = [
        [1 - 2 * y ** 2 - 2 * z ** 2, 2 * x * y - 2 * w * z, 2 * x * z + 2 * w * y, 0],
        [2 * x * y + 2 * w * z, 1 - 2 * x ** 2 - 2 * z ** 2, 2 * y * z - 2 * w * x, 0],
        [2 * x * z - 2 * w * y, 2 * y * z + 2 * w * x, 1 - 2 * x ** 2 - 2 * y ** 2, 0],
        [0, 0, 0, 1]
    ]

    scene = AirplaneScene(coordinate_rect=(-3, -3, -3, 3, 3, 3))

    M_final = Mat4x4()
    M_final.data = np.array(R_matrix, dtype=float)

    anim = TrsTransformationAnimation(
        end=M_final,
        frames=60,
        channel="airplane"
    )

    scene.add_animation(anim)
    scene.show()