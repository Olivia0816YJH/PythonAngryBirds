import pygame

import pymunk as pm
from pytmx import TiledImageLayer

from pytmx import load_pygame, TiledObjectGroup

from step_sample.bird import StandbyBird
from step_sample import Material
from step_sample.pig import Pig
from src.utils.init_resources import get_bird_info, get_material_info, get_pig_info
from src.utils.pm_utils import to_pymunk

SLING_HEIGHT = 105
LEFT_SLING_WIDTH = 15
BIRD_START_Y = 10



def create_object(level_map_file, space, surface):
    load_pygame(level_map_file)
    static_body = space.static_body
    bird_group = pygame.sprite.Group()
    pig_group= pygame.sprite.Group()
    material_group = pygame.sprite.Group()
    background_file_name = "level-1.png"

    for layer in tmx_data.visible_layers:
        if isinstance(layer, TiledObjectGroup):
            for obj in layer:
                if obj.kind == "bird":
                    standby_bird = StandbyBird(get_bird_info(obj.name), obj.x, obj.y, surface)
                    bird_group.add(standby_bird)
                elif obj.kind == "material":
                    material = Material(get_material_info(obj.name), obj.x, obj.y, space, surface)
                    material_group.add(material)
                elif obj.kind == "board":
                    x, y = to_pymunk(obj.x, obj.y, surface)
                    line = pm.Segment(static_body, (0, y), (x + obj.width, y), 1.0)
                    line.elasticity = 0.95
                    line.friction = 1
                    line.collision_type = 1
                    space.add(line)
                    border_y = obj.y
                elif obj.kind == "pig":
                    pig = Pig(get_pig_info("pig"), obj.x, obj.y, space, surface)
                    pig_group.add(pig)
                elif obj.kind == "sling":
                    sling_x = obj.x
        elif isinstance(layer, TiledImageLayer):
            background_file_name = layer.background_file_name
    sling_y = border_y - SLING_HEIGHT

    return bird_group, pig_group, material_group, background_file_name, sling_x, sling_y


class Level:
    def __init__(self, name, level_map_file, space, surface):
        self.bird_group, self.pig_group, self.material_group, \
            self.background_file_name, self.sling_x, self.sling_y = create_object(level_map_file, space, surface)

        self.space = space
        self.surface = surface
        self.name = name

        # 加载图片文件
        self.background_image = pygame.image.load("./resources/images/level/" + self.background_file_name).convert()

    def run(self):
        # 绘制图片到显示窗口
        self.surface.blit(self.background_image, (0, 0))
        # 显示角色在（200，200）的位置
        for bird in self.bird_group:
            bird.run()
        for material in self.material_group:
            material.run()
        for pig in self.pig_group:
            pig.run()