import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.TranslationAnimation import TranslationAnimation
from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

CUBE_KEY = "cube"

class TransformScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.4, color="cyan", edge_color="blue")
        self.cube.show_local_frame()
        self.cube.pivot(1, 1, 1)
        self.cube.show_pivot()
        self[CUBE_KEY] = self.cube

if __name__ == '__main__':
    scene = TransformScene(coordinate_rect=(-5, -1, 0, 3, 6, 6))

    scale_anim = ScaleAnimation(
        end=Vec3(2, 1, 1),
        frames=60,
        channel=CUBE_KEY
    )

    ax_y = Vec4(0, 1, 0).normalized()
    rotate_anim = RotationAnimation(
        end=np.radians(45),
        axis=ax_y,
        frames=60,
        channel=CUBE_KEY
    )

    move_anim = TranslationAnimation(
        end=Vec3(-3, 4, 2),
        frames=60,
        channel=CUBE_KEY
    )

    scene.add_animation(scale_anim)
    scene.add_animation(rotate_anim)
    scene.add_animation(move_anim)

    scene.show()