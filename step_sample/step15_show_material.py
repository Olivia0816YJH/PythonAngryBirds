import sys

import pygame
import pymunk as pm

from step_sample import Material
from src.utils.init_resources import init_all_sprite_info
from src.utils.init_resources import get_material_info


def step15_show_material():
    """
    step15: 创建并显示其他的建筑材料
    :return:
    """
    # 初始化pygame
    pygame.init()
    # 创建游戏的窗口 658 * 370 根据要显示图片的大小设置
    screen = pygame.display.set_mode((658, 370), 0, 32)
    # 初始化 pymunk
    space = pm.Space()
    space.gravity = (0.0, -900.0)

    # 初始化资源
    init_all_sprite_info()
    # 获取游戏时钟
    clock = pygame.time.Clock()

    # 加载图片文件
    background = pygame.image.load("./resources/images/level/level_1.png").convert()
    material = Material(get_material_info("boxWood"), 100, 200, space, screen)
    while True:
        # 游戏循环
        for event in pygame.event.get():
            # 关闭事件，进行退出处理
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        # 绘制图片到显示窗口
        screen.blit(background, (0, 0))
        # 显示角色在（200，200）的位置
        material.run()

        # 通过时钟对象指定循环频率
        clock.tick(50)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()

        dt = 1.0 / 50.0
        space.step(dt)


if __name__ == '__main__':
    """
    通过main函数调用step15_show_material
    """
    step15_show_material()