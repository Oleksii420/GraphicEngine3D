import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec4 import Vec4

CUBE_KEY = "cube_anim"

class EulerAnimatedScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.6, color="cyan", edge_color="blue", line_width=2.0)
        self.cube.show_local_frame()
        self[CUBE_KEY] = self.cube

if __name__ == '__main__':
    scene = EulerAnimatedScene(coordinate_rect=(-2, -2, -2, 3, 3, 3))

    anim_x = RotationAnimation(
        end=np.radians(30),
        axis=Vec4(1, 0, 0).normalized(),
        frames=45,
        channel=CUBE_KEY
    )

    anim_y = RotationAnimation(
        end=np.radians(45),
        axis=Vec4(0, 1, 0).normalized(),
        frames=45,
        channel=CUBE_KEY
    )

    anim_z = RotationAnimation(
        end=np.radians(60),
        axis=Vec4(0, 0, 1).normalized(),
        frames=45,
        channel=CUBE_KEY
    )

    scene.add_animation(anim_x)
    scene.add_animation(anim_y)
    scene.add_animation(anim_z)

    scene.show()