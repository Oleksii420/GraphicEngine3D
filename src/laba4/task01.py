import numpy as np

from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4
from src.math.Vec4 import Vec4


class QuatRotationScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.point = Cube(alpha=1.0, color="red", edge_color="black")

        M_init = Mat4x4.translation(1, 0, 0)

        scale_init = Mat4x4.scale(0.1, 0.1, 0.1)
        self.point.transformation = M_init * scale_init

        self["point"] = self.point


if __name__ == '__main__':
    v = np.array([0, 1, 0, 0])

    theta = np.radians(90)
    w = np.cos(theta / 2)
    z = np.sin(theta / 2)

    q = np.array([w, 0, 0, z])
    q_inv = np.array([w, 0, 0, -z])

    print(f"Початковий вектор (чистий кватерніон): v = {v}")
    print(f"Кватерніон обертання: q = [{q[0]:.3f}, {q[1]:.3f}, {q[2]:.3f}, {q[3]:.3f}]")
    print(f"Обернений кватерніон: q^-1 = [{q_inv[0]:.3f}, {q_inv[1]:.3f}, {q_inv[2]:.3f}, {q_inv[3]:.3f}]")


    def quat_mult(q1, q2):
        w1, x1, y1, z1 = q1
        w2, x2, y2, z2 = q2
        return np.array([
            w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
            w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2
        ])


    q_times_v = quat_mult(q, v)
    v_prime = quat_mult(q_times_v, q_inv)

    print(
        f"\nПроміжний результат q * v: [{q_times_v[0]:.3f}, {q_times_v[1]:.3f}, {q_times_v[2]:.3f}, {q_times_v[3]:.3f}]")
    print(
        f"Фінальний результат v' = q * v * q^-1: [{v_prime[0]:.3f}, {v_prime[1]:.3f}, {v_prime[2]:.3f}, {v_prime[3]:.3f}]")

    scene = QuatRotationScene(coordinate_rect=(-2, -2, -2, 2, 2, 2))

    anim = RotationAnimation(
        end=np.radians(90),
        axis=Vec4(0, 0, 1),
        frames=60,
        channel="point"
    )

    scene.add_animation(anim)
    scene.show()