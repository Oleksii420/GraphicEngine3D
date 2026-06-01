import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

CUBE_KEY = "main_cube"


class PivotTaskScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cube = Cube(alpha=0.4, color="cyan", edge_color="blue")
        self.cube.show_local_frame()

        self.cube.pivot(2, 0, 3)
        self.cube.show_pivot()

        self[CUBE_KEY] = self.cube


if __name__ == '__main__':
    scene = PivotTaskScene(
        coordinate_rect=(-4, -1, -1, 4, 5, 8)
    )

    ax_y = Vec4(0, 1, 0)
    rotate_anim = RotationAnimation(
        end=np.radians(45),
        axis=ax_y,
        frames=60,
        channel=CUBE_KEY
    )

    move_anim = TranslationAnimation(
        end=Vec3(-1, 2, 4),
        frames=60,
        channel=CUBE_KEY
    )

    scene.add_animation(rotate_anim)
    scene.add_animation(move_anim)

    scene.show()