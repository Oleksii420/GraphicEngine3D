import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

CUBE_KEY = "main_cube"


class Task2_3D_Scene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cube = Cube(alpha=0.4, color="cyan", edge_color="blue")
        self.cube.show_local_frame()
        self.cube.pivot(1, 0.5, 0.5)
        self.cube.show_pivot()
        self[CUBE_KEY] = self.cube


if __name__ == '__main__':
    scene = Task2_3D_Scene(
        coordinate_rect=(-3, -3, -3, 6, 6, 6)
    )

    scale_anim = ScaleAnimation(
        end=Vec3(2, 2, 0.5),
        frames=60,
        channel=CUBE_KEY
    )

    ax = Vec4(1, 0, 1).normalized()
    rotate_anim = RotationAnimation(
        end=np.radians(60),
        axis=ax,
        frames=60,
        channel=CUBE_KEY
    )

    move_anim = TranslationAnimation(
        end=Vec3(-1, 2, 1),
        frames=60,
        channel=CUBE_KEY
    )

    scene.add_animation(scale_anim)
    scene.add_animation(rotate_anim)
    scene.add_animation(move_anim)

    scene.show()