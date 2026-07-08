
import pygame.sprite
import pymunk as pm
from pymunk.pygame_util import to_pygame

from step_sample import ActionByMulti
from src.utils.pm_utils import to_pymunk


class Pig(pygame.sprite.Sprite):
    """
    猪
    """

    def __init__(self, pig_info, pos_x: int, pos_y: int, space, surface):
        super(Pig, self).__init__()

        self.surface = surface
        self.space = space
        # 半径
        self.radius = pig_info["radius"]
        # 质量
        self.mass = pig_info["mass"]

        # 旋转力矩
        inertia = pm.moment_for_circle(self.mass, 0, self.radius, (0, 0))
        body = pm.Body(self.mass, inertia)
        body.position = to_pymunk(pos_x - self.radius, pos_y - self.radius, surface)

        # 形状
        shape = pm.Circle(body, self.radius, (0, 0))
        # 弹性
        shape.elasticity = pig_info["elasticity"]
        # 摩擦
        shape.friction = pig_info["friction"]
        # 碰撞类型
        shape.collision_type = pig_info["collision_type"]

        # 添加body
        space.add(body, shape)

        self.body = body
        self.shape = shape
        self.action = ActionByMulti(pig_info["images"], True)

    def run(self):
        """
        运行绘制
        """
        # 获取位置信息
        # self.body.position 是 pymunk 的 Vec2d 类型，表示物理空间中的二维向量坐标 (包含 x, y 属性)
        # to_pygame 函数将 Vec2d 坐标转换为 pygame 的 tuple (元组) 类型，即包含 (x, y) 的坐标元组
        pos_tuple = to_pygame(self.body.position, self.surface)
        pos_x, pos_y = pos_tuple
        pos_x -= self.radius
        pos_y -= self.radius
        current_image = self.action.get_image()
        self.surface.blit(current_image, (pos_x, pos_y))
        pygame.draw.circle(self.surface, (0, 0, 255), (pos_x + self.radius, pos_y + self.radius), self.radius, 4)
