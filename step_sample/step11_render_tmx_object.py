import sys

import pygame
import pymunk as pm
from pytmx import TiledObjectGroup

from src.utils.pm_utils import to_pymunk
from step_sample.pygame_demo import TiledRenderer
from step_sample.wood_small import SmallWood, init_image


def create_object(tiledRender, space, surface):
    wood_image_dict = init_image()
    wood_group = pygame.sprite.Group()
    static_body = space.static_body

    for layer in tiledRender.tmx_data.visible_layers:
        if isinstance(layer, TiledObjectGroup):
            for obj in layer:
                if obj.name == "box":
                    wood = SmallWood("box", wood_image_dict["box"], obj.x, obj.y, obj.width, obj.height, space, surface)
                    wood_group.add(wood)

                elif obj.name == "horizontal":
                    wood = SmallWood("horizontal", wood_image_dict["horizontal"], obj.x, obj.y, obj.width, obj.height, space, surface)
                    wood_group.add(wood)

                elif obj.name == "board":
                    x, y = to_pymunk(obj.x, obj.y, surface)
                    line = pm.Segment(static_body, (0, y), (x + obj.width, y), 1.0)
                    line.elasticity = 0.95
                    line.friction = 1
                    line.collision_type = 1
                    space.add(line)

    return wood_group


def step11_txm_render_object():
    """
    step11: 渲染txm的对象
    """
    # 初始化 pymunk
    space = pm.Space()
    space.gravity = (0.0, -700.0)

    # 初始化pygame
    pygame.init()
    # 获取游戏时钟
    clock = pygame.time.Clock()
    # 创建游戏的窗口 658 * 370 根据要显示图片的大小设置
    screen = pygame.display.set_mode((658, 370), 0, 32)

    # 加载图片文件
    background = pygame.image.load("./resources/level_1.png").convert()
    tiled_render = TiledRenderer("resources/render_test_object.tmx")
    wood_group = create_object(tiled_render, space, screen)

    print(len(wood_group))


    # 游戏循环
    while True:
        # 获取事件 包括键盘，鼠标等输入事件
        for event in pygame.event.get():
            # 关闭事件，进行退出处理
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        # 绘制图片到显示窗口
        screen.blit(background, (0, 0))
        # 显示角色在（200，200）的位置
        # bird.draw(screen)
        for item in wood_group:
            item.run()

        # 通过时钟对象指定循环频率
        clock.tick(40)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()
        space.step(1.0/40.0)


if __name__ == '__main__':
    """
    通过main函数调用step11_txm_render_object
    """
    step11_txm_render_object()