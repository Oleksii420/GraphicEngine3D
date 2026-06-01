import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.model.Model import Model
from src.engine.model.SimplePolygon import SimplePolygon
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec4 import Vec4

class Rectangle(Model):
    def __init__(self, alpha=1.0, color="orange", edge_color="red", line_width=2.0):
        super().__init__()
        self.polygons = []
        v = [
            [1, 2, 0],
            [4, 2, 0],
            [4, 5, 0],
            [1, 5, 0]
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

RECT_KEY = "rect"

class TaskScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.rect = Rectangle(alpha=0.5)
        self.rect.show_local_frame()
        self.rect.pivot(3, 3, 0)
        self.rect.show_pivot()
        self[RECT_KEY] = self.rect

if __name__ == '__main__':
    scene = TaskScene(coordinate_rect=(0, 0, -3, 6, 6, 4))

    ax_y = Vec4(0, 1, 0)
    rotate_anim_y = RotationAnimation(
        end=np.radians(60),
        axis=ax_y,
        frames=60,
        channel=RECT_KEY
    )

    ax_x = Vec4(1, 0, 0)
    rotate_anim_x = RotationAnimation(
        end=np.radians(30),
        axis=ax_x,
        frames=60,
        channel=RECT_KEY
    )

    scene.add_animation(rotate_anim_y)
    scene.add_animation(rotate_anim_x)

    scene.show()