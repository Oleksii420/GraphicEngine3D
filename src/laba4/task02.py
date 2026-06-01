import numpy as np
from src.engine.animation.TrsTransformationAnimation import TrsTransformationAnimation
from src.engine.model.Model import Model
from src.engine.model.SimplePolygon import SimplePolygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4

class Tetrahedron(Model):
    def __init__(self, alpha=1.0, color="lime", edge_color="green", line_width=1.5):
        super().__init__()
        self.polygons = []
        v = [
            [0, 0, 0],
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1]
        ]
        faces = [
            [v[0], v[1], v[2]],
            [v[0], v[1], v[3]],
            [v[0], v[2], v[3]],
            [v[1], v[2], v[3]]
        ]
        for face in faces:
            self.polygons.append(
                SimplePolygon(*face, color=color, edgecolor=edge_color, alpha=alpha, line_width=line_width)
            )

    def draw_model(self, plt_axis):
        for polygon in self.polygons:
            polygon.transformation = self.transformation
            polygon.pivot(self._pivot)
            polygon.draw(plt_axis)

    def apply_transformation_to_geometry(self):
        super().apply_transformation_to_geometry()
        for polygon in self.polygons:
            polygon.apply_transformation_to_geometry()

class QuatCombineScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tetra = Tetrahedron(alpha=0.6)
        self.tetra.show_local_frame()
        self["tetra"] = self.tetra

if __name__ == '__main__':
    def quat_mult(q1, q2):
        w1, x1, y1, z1 = q1
        w2, x2, y2, z2 = q2
        return np.array([
            w1*w2 - x1*x2 - y1*y2 - z1*z2,
            w1*x2 + x1*w2 + y1*z2 - z1*y2,
            w1*y2 - x1*z2 + y1*w2 + z1*x2,
            w1*z2 + x1*y2 - y1*x2 + z1*w2
        ])

    theta1 = np.radians(45)
    q1 = np.array([np.cos(theta1/2), np.sin(theta1/2), 0, 0])

    theta2 = np.radians(30)
    q2 = np.array([np.cos(theta2/2), 0, np.sin(theta2/2), 0])

    q_total = quat_mult(q2, q1)

    w, x, y, z = q_total

    vertices = [
        np.array([0, 0, 0, 0]),
        np.array([0, 1, 0, 0]),
        np.array([0, 0, 1, 0]),
        np.array([0, 0, 0, 1])
    ]

    q_inv = np.array([w, -x, -y, -z])

    for i, v in enumerate(vertices):
        q_v = quat_mult(q_total, v)
        v_prime = quat_mult(q_v, q_inv)
        print(f"V{i}': [{v_prime[1]:.3f}, {v_prime[2]:.3f}, {v_prime[3]:.3f}]")

    R_matrix = [
        [1 - 2*y**2 - 2*z**2, 2*x*y - 2*w*z,     2*x*z + 2*w*y,     0],
        [2*x*y + 2*w*z,     1 - 2*x**2 - 2*z**2, 2*y*z - 2*w*x,     0],
        [2*x*z - 2*w*y,     2*y*z + 2*w*x,     1 - 2*x**2 - 2*y**2, 0],
        [0,                 0,                 0,                 1]
    ]

    scene = QuatCombineScene(coordinate_rect=(-1, -1, -1, 2, 2, 2))

    M_final = Mat4x4()
    M_final.data = np.array(R_matrix, dtype=float)

    anim = TrsTransformationAnimation(
        end=M_final,
        frames=60,
        channel="tetra"
    )

    scene.add_animation(anim)
    scene.show()