import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Model import Model
from src.engine.model.SimplePolygon import SimplePolygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4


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


TETRA_KEY = "rand_tetra"


class Task5Scene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.tetra = Tetrahedron(alpha=0.5)
        self.tetra.show_local_frame()
        self[TETRA_KEY] = self.tetra


if __name__ == '__main__':
    # 1. ГЕНЕРАЦІЯ ВИПАДКОВИХ ПАРАМЕТРІВ
    np.random.seed()

    rand_angle_deg = np.random.uniform(10, 90)
    rand_angle_rad = np.radians(rand_angle_deg)

    rx, ry, rz = np.random.uniform(-1, 1, 3)
    axis_length = np.sqrt(rx ** 2 + ry ** 2 + rz ** 2)
    rx, ry, rz = rx / axis_length, ry / axis_length, rz / axis_length
    rand_axis = Vec4(rx, ry, rz).normalized()

    tx, ty, tz = np.random.uniform(-5, 5, 3)
    rand_translation = Vec3(tx, ty, tz)

    print("=== ЗАВДАННЯ 5: РАНДОМІЗОВАНІ ТРАНСФОРМАЦІЇ ===")
    print(f"1. Випадковий кут: {rand_angle_deg:.2f}°")
    print(f"   Випадкова вісь: ({rx:.3f}, {ry:.3f}, {rz:.3f})")
    print(f"2. Випадкове переміщення: ({tx:.3f}, {ty:.3f}, {tz:.3f})\n")

    # 2. ОБЧИСЛЕННЯ МАТРИЦЬ І КООРДИНАТ
    R_mat = Mat4x4.rotation(rand_angle_rad, rand_axis)
    T_mat = Mat4x4.translation(rand_translation)

    M_final = T_mat * R_mat

    print("--- Загальна матриця трансформації (M = T * R) ---")
    # ТУТ БУЛА ПОМИЛКА: використовуємо .data замість .m
    for row in M_final.data:
        print(f"[{row[0]:6.3f}, {row[1]:6.3f}, {row[2]:6.3f}, {row[3]:6.3f}]")
    print()

    vertices = [
        Vec4(0, 0, 0, 1),
        Vec4(1, 0, 0, 1),
        Vec4(0, 1, 0, 1),
        Vec4(0, 0, 1, 1)
    ]

    print("--- Нові координати тетраедра ---")
    for i, v in enumerate(vertices):
        v_new = M_final * v
        print(
            f"V{i}: початкова ({v.x:.1f}, {v.y:.1f}, {v.z:.1f}) -> нова ({v_new.x:.3f}, {v_new.y:.3f}, {v_new.z:.3f})")
    print("===================================================\n")

    # 3. ВІЗУАЛІЗАЦІЯ
    scene = Task5Scene(coordinate_rect=(-7, -7, -7, 7, 7, 7))

    rotate_anim = RotationAnimation(
        end=rand_angle_rad,
        axis=rand_axis,
        frames=60,
        channel=TETRA_KEY
    )

    move_anim = TranslationAnimation(
        end=rand_translation,
        frames=60,
        channel=TETRA_KEY
    )

    scene.add_animation(rotate_anim)
    scene.add_animation(move_anim)

    scene.show()