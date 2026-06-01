import numpy as np
from src.engine.model.Cube import Cube
from src.engine.scene.AnimatedScene import AnimatedScene
from src.math.Mat4x4 import Mat4x4


class GimbalTaskScene(AnimatedScene):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cube_xyz = Cube(alpha=0.6, color="cyan", edge_color="blue", line_width=2.0)
        self.cube_xyz.show_local_frame()
        self["cube_xyz"] = self.cube_xyz

        self.cube_zyx = Cube(alpha=0.6, color="magenta", edge_color="red", line_style="-.")
        self.cube_zyx.show_local_frame()
        self["cube_zyx"] = self.cube_zyx


if __name__ == '__main__':
    scene = GimbalTaskScene(coordinate_rect=(-2, -2, -2, 3, 3, 3))

    Mx = Mat4x4.rotation_x(np.radians(45))
    My = Mat4x4.rotation_y(np.radians(30))
    Mz = Mat4x4.rotation_z(np.radians(60))

    M_xyz = Mz * My * Mx
    M_zyx = Mx * My * Mz

    scene["cube_xyz"].transformation = M_xyz
    scene["cube_zyx"].transformation = M_zyx

    scene.show()