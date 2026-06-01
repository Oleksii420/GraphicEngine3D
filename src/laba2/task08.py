import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Model import Model
from src.engine.model.SimplePolygon import SimplePolygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

class Triangle(Model):
    def __init__(self, alpha=1.0, color="magenta", edge_color="purple", line_width=2.0):
        super().__init__()
        self.polygons = []
        v = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        self.polygons.append(
            SimplePolygon(*v, color=color, edgecolor=edge_color, alpha=alpha, line_width=line_width)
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

TRIANGLE_KEY = "main_triangle"

class TaskScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.triangle = Triangle(alpha=0.6)
        self.triangle.show_local_frame()
        self.triangle.pivot(2, 3, 4)
        self.triangle.show_pivot()
        self[TRIANGLE_KEY] = self.triangle

if __name__ == '__main__':
    scene = TaskScene(coordinate_rect=(0, -2, 2, 8, 9, 12))

    ax_rot = Vec4(1, 1, 1).normalized()
    rotate_anim = RotationAnimation(
        end=np.radians(90),
        axis=ax_rot,
        frames=60,
        channel=TRIANGLE_KEY
    )

    move_anim = TranslationAnimation(
        end=Vec3(0, -3, 2),
        frames=60,
        channel=TRIANGLE_KEY
    )

    scene.add_animation(rotate_anim)
    scene.add_animation(move_anim)

    scene.show()