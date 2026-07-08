

import pygame.sprite
import pymunk as pm
from pymunk import Vec2d
from pymunk.pygame_util import to_pygame

from step_sample.action_muti_image import ActionByMultiImage

from src.utils.pm_utils import to_pymunk


class ActivePmBird(pygame.sprite.Sprite):
    """
    欢迎界面小红
    """
    pos_x = 20
    pos_y = 300
    step = 10
    image_width = 30
    image_height = 30

    image_start_x = 90
    image_start_y =18
    action = None

    # 抛物线
    speed_x = 5  # 水平匀速
    speed_y = 20

    mass = 40
    radius = 34


    def __init__(self, image_path: str, pos_x, pos_y, space, surface):
        super(ActivePmBird, self).__init__()
        self.image_width = 30
        self.image_height = 30
        self.image_file_path = image_path
        self.image_start_x = 90
        self.image_start_y = 18
        self.surface = surface

        self.action = ActionByMultiImage(image_path, self.image_start_x, self.image_start_y,
                                    self.image_width, self.image_height, 1,
                                    4, True)

        self.init_x = pos_x
        self.init_y = pos_y

        self.pos_x = self.init_x
        self.pos_y = self.init_y

        """
        当前小鸟的基础属性
        """
        self.rect = pygame.Rect(self.pos_x, self.pos_y, self.image_width, self.image_height)

        self.space = space

        inertia = pm.moment_for_circle(self.mass, 0, self.radius,(0,0))

        self.body = pm.Body(self.mass, inertia)

        self.body.position = to_pymunk(pos_x + self.radius, pos_y + self.radius, self.surface)

        impulse = Vec2d(150, 50) * 50
        self.body.apply_impulse_at_local_point(impulse)
        self.shape = pm.Circle(self.body, self.radius, (0,0))
        self.shape.elasticity = 0.95
        self.shape.friction = 1
        self.shape.collision_type = 0
        self.space.add(self.body, self.shape)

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
