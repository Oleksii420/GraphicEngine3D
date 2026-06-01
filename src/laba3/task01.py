import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

CUBE_KEY = "cube"

class EulerTask1Scene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.5, color="cyan", edge_color="blue")
        self.cube.show_local_frame()
        self[CUBE_KEY] = self.cube

if __name__ == '__main__':
    scene = EulerTask1Scene(coordinate_rect=(-4, -1, 0, 3, 5, 6))

    scale_anim = ScaleAnimation(
        end=Vec3(2, 0.5, 1),
        frames=40,
        channel=CUBE_KEY
    )

    ax_x = Vec4(1, 0, 0)
    rotate_anim_x = RotationAnimation(
        end=np.radians(30),
        axis=ax_x,
        frames=40,
        channel=CUBE_KEY
    )

    ax_y = Vec4(0, 1, 0)
    rotate_anim_y = RotationAnimation(
        end=np.radians(45),
        axis=ax_y,
        frames=40,
        channel=CUBE_KEY
    )

    ax_z = Vec4(0, 0, 1)
    rotate_anim_z = RotationAnimation(
        end=np.radians(60),
        axis=ax_z,
        frames=40,
        channel=CUBE_KEY
    )

    move_anim = TranslationAnimation(
        end=Vec3(-3, 2, 5),
        frames=40,
        channel=CUBE_KEY
    )

    scene.add_animation(scale_anim)
    scene.add_animation(rotate_anim_x)
    scene.add_animation(rotate_anim_y)
    scene.add_animation(rotate_anim_z)
    scene.add_animation(move_anim)

    scene.show()