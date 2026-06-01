import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec4 import Vec4

CUBE_KEY = "lerp_cube"


class LerpEulerScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cube = Cube(alpha=0.6, color="yellow", edge_color="orange", line_width=2.0)
        self.cube.show_local_frame()
        self[CUBE_KEY] = self.cube


if __name__ == '__main__':
    scene = LerpEulerScene(coordinate_rect=(-1, -2, -1, 3, 3, 3))

    anim_x = RotationAnimation(
        end=np.radians(90),
        axis=Vec4(1, 0, 0),
        frames=100,
        channel=CUBE_KEY
    )

    anim_y = RotationAnimation(
        end=np.radians(90),
        axis=Vec4(0, 1, 0),
        frames=100,
        channel=CUBE_KEY
    )

    anim_z = RotationAnimation(
        end=np.radians(90),
        axis=Vec4(0, 0, 1),
        frames=100,
        channel=CUBE_KEY
    )

    scene.add_animation(anim_x)
    scene.add_animation(anim_y)
    scene.add_animation(anim_z)

    scene.show()