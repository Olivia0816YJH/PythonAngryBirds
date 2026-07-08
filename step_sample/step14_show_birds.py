import sys

import pygame
import pymunk as pm
from pymunk import Vec2d
from src.utils.pm_utils import to_pymunk

from step_sample.bird import Bird, StandbyBird
from src.utils.init_resources import init_all_sprite_info, get_bird_info


def step14_show_birds():
    """
    step6: 碰撞
    :return:
    """
    # 初始化pygame
    pygame.init()
    # 获取游戏时钟
    clock = pygame.time.Clock()
    # 创建游戏的窗口 658 * 370 根据要显示图片的大小设置
    screen = pygame.display.set_mode((658, 370), 0, 32)
    # 初始化 pymunk
    space = pm.Space()
    space.gravity = (0.0, -900.0)
    # 初始化资源
    init_all_sprite_info()

    # 加载图片文件
    background_surface = pygame.image.load("./resources/welcome.png").convert()
    standby_bird = StandbyBird(get_bird_info("red bird"), 50, 50, screen)

    # 精灵
    red_bird = Bird(get_bird_info("redBird"), 20, 100, Vec2d(150, 50), space, screen)
    blue_bird = Bird(get_bird_info("blueBird"), 120, 100, Vec2d(150, 50), space, screen)

    x, y = to_pymunk(658, 370, screen)
    static_body = space.static_body
    static_lines = [pm.Segment(static_body, (0.0, y), (x, y), 0.0)]
    for line in static_lines:
        line.elasticity = 0.95
        line.friction = 1
        line.collision_type = 1
    space.add(*static_lines)


    while True:
        # 游戏循环
        for event in pygame.event.get():
            # 关闭事件，进行退出处理
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        # 绘制图片到显示窗口
        screen.blit(background_surface, (0, 0))
        # 显示角色在（200，200）的位置
        standby_bird.run(

        )
        red_bird.run()
        blue_bird.run()

        # 通过时钟对象指定循环频率
        clock.tick(40)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()

        space.step(1.0 / 40.0)


if __name__ == '__main__':
    """
    通过main函数调用step14_show_birds
    """
    step14_show_birds()