import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

CUBE_KEY = "cube"

class Task3_3D_Scene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.4, color="cyan", edge_color="blue")
        self.cube.show_local_frame()
        self[CUBE_KEY] = self.cube

if __name__ == '__main__':
    scene = Task3_3D_Scene(
        coordinate_rect=(-2, -3, 0, 6, 2, 4)
    )

    ax_z = Vec4(0, 0, 1).normalized()
    rotate_anim_1 = RotationAnimation(
        end=np.radians(60),
        axis=ax_z,
        frames=60,
        channel=CUBE_KEY
    )

    ax_diag = Vec4(1, 1, 1).normalized()
    rotate_anim_2 = RotationAnimation(
        end=np.radians(45),
        axis=ax_diag,
        frames=60,
        channel=CUBE_KEY
    )

    move_anim = TranslationAnimation(
        end=Vec3(4, -2, 1),
        frames=60,
        channel=CUBE_KEY
    )

    scene.add_animation(rotate_anim_1)
    scene.add_animation(rotate_anim_2)
    scene.add_animation(move_anim)

    scene.show()