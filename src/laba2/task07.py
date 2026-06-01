import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.animation.ScaleAnimation import ScaleAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec3 import Vec3
from src.math.Vec4 import Vec4

CUBE_KEY = "main_cube"

class PivotScaleRotateScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cube = Cube(alpha=0.4, color="cyan", edge_color="blue")
        self.cube.show_local_frame()
        self.cube.pivot(1, 2, 3)
        self.cube.show_pivot()
        self[CUBE_KEY] = self.cube

if __name__ == '__main__':
    scene = PivotScaleRotateScene(coordinate_rect=(-2, -2, -7, 4, 4, 4))

    scale_anim = ScaleAnimation(
        end=Vec3(1, 1, 3),
        frames=60,
        channel=CUBE_KEY
    )

    ax_z = Vec4(0, 0, 1).normalized()
    rotate_anim = RotationAnimation(
        end=np.radians(30),
        axis=ax_z,
        frames=60,
        channel=CUBE_KEY
    )

    scene.add_animation(scale_anim)
    scene.add_animation(rotate_anim)

    scene.show()