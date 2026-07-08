
import pygame.sprite
import pymunk as pm
from step_sample import ActionByMulti
from pymunk.pygame_util import to_pygame

from src.utils.pm_utils import to_pymunk


class StandbyBird(pygame.sprite.Sprite):
    """
    等待的小鸟
    """

    def __init__(self, bird_info, pos_x, pos_y, surface):
        super(StandbyBird, self).__init__()
        # 半径
        self.is_dead = False
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.radius = bird_info["radius"]
        self.action = ActionByMulti(bird_info["images"], True)
        self.surface = surface
        self.bird_info = bird_info

    def move(self):
        """
        绘制并运行
        """
        # 获取位置信息
        if self.is_dead is False:
            current_image = self.action.get_image()
            self.surface.blit(current_image, (self.pos_x, self.pos_y))
            pygame.draw.circle(self.surface, (0, 0, 255),
                               (self.pos_x + self.radius, self.pos_y + self.radius),
                               self.radius, 4)


class Bird(pygame.sprite.Sprite):
    """
    飞行
    """
    mass = 40

    def __init__(self, bird_info, pos_x, pos_y, impulse, space, surface):
        super(Bird, self).__init__()
        self.impulse = impulse * 150
        self.space = space
        self.surface = surface
        # 半径
        self.radius = bird_info["radius"]
        # 质量
        self.mass = bird_info["mass"]
        inertia = pm.moment_for_circle(self.mass, 0, self.radius, (0, 0))

        self.body = pm.Body(self.mass, inertia)

        self.body.position = to_pymunk(pos_x + self.radius, pos_y + self.radius, self.surface)

        self.body.apply_impulse_at_local_point(impulse)
        self.shape = pm.Circle(self.body, self.radius, (0, 0))
        # 冲力
        self.body.apply_impulse_at_local_point(self.impulse)
        # 形状
        shape = pm.Circle(self.body, self.radius, (0, 0))
        # 弹性
        shape.elasticity = bird_info["elasticity"]
        # 摩擦
        shape.friction = bird_info["friction"]
        # 碰撞类型
        shape.collision_type = bird_info["collision_type"]
        # 添加body
        space.add(self.body, shape)

        self.action = ActionByMulti(bird_info["images"], True)


    def move(self):
        if self.pos_x >= 658:
            self.pos_x = self.init_x
            self.pos_y = self.init_y
            return

        self.pos_x += self.speed_x
        self.pos_y -= self.speed_y
        self.step -= 4
        if self.speed_y <= -20:
            self.speed_y = 20
            self.pos_y = self.init_y

    def run(self):
        """
        运行并绘制
        """
        self.pos_x, self.pos_y = to_pygame(self.body.position, self.surface)
        self.pos_x += self.radius
        self.pos_y -= self.radius

        current_image = self.action.get_image()
        self.surface.blit(current_image, (self.pos_x, self.pos_y))

        pygame.draw.circle(self.surface, (0, 0, 225),
                           (self.pos_x + self.radius, self.pos_y + self.radius),
                           self.radius, 4)

        self.rect = pygame.Rect(self.pos_x, self.pos_y, 2*self.radius, 2*self.radius)
