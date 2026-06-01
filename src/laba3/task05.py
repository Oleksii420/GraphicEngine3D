import numpy as np
from src.engine.animation.RotationAnimation import RotationAnimation
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Vec4 import Vec4


class GimbalSumAnimatedScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cube_base = Cube(alpha=0.6, color="cyan", edge_color="blue", line_width=2.0)
        self.cube_base.show_local_frame()
        self["cube_base"] = self.cube_base

        self.cube_perturbed = Cube(alpha=0.6, color="magenta", edge_color="red", line_style="-.")
        self.cube_perturbed.show_local_frame()
        self["cube_perturbed"] = self.cube_perturbed


if __name__ == '__main__':
    scene = GimbalSumAnimatedScene(coordinate_rect=(-2, -2, -2, 3, 3, 3))

    b_anim_x = RotationAnimation(end=np.radians(30), axis=Vec4(1, 0, 0), frames=60, channel="cube_base")
    b_anim_y = RotationAnimation(end=np.radians(90), axis=Vec4(0, 1, 0), frames=60, channel="cube_base")
    b_anim_z = RotationAnimation(end=np.radians(45), axis=Vec4(0, 0, 1), frames=60, channel="cube_base")

    p_anim_x = RotationAnimation(end=np.radians(40), axis=Vec4(1, 0, 0), frames=60, channel="cube_perturbed")
    p_anim_y = RotationAnimation(end=np.radians(90), axis=Vec4(0, 1, 0), frames=60, channel="cube_perturbed")
    p_anim_z = RotationAnimation(end=np.radians(35), axis=Vec4(0, 0, 1), frames=60, channel="cube_perturbed")

    scene.add_animation(b_anim_x)
    scene.add_animation(b_anim_y)
    scene.add_animation(b_anim_z)

    scene.add_animation(p_anim_x)
    scene.add_animation(p_anim_y)
    scene.add_animation(p_anim_z)

    scene.show()