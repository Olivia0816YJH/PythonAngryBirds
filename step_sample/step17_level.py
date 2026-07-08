import pygame
import pymunk as pm

from step_sample import Level
from src.utils.init_resources import init_all_sprite_info


def step17_level():
    """
    step17_level 关卡
    """
    # 初始化pygame
    pygame.init()
    # 创建游戏的窗口 658 * 370 根据要显示图片的大小设置
    screen = pygame.display.set_mode((658, 370), 0, 32)
    # 初始化资源
    init_all_sprite_info()
    # 初始化 pymunk
    space = pm.Space()
    space.gravity = (0.0, -700.0)

    # 获取游戏时钟
    clock = pygame.time.Clock()

    level1 = Level("level1", "./resources/level/level-1.tmx", space, screen)

    while True:
        # 游戏循环
        for event in pygame.event.get():
            # 关闭事件，进行退出处理
            if event.type == pygame.QUIT:
                exit()
        level1.run()
        # 通过时钟对象指定循环频率
        clock.tick(50)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()

        dt = 1.0 / 50.0
        space.step(dt)

if __name__ == '__main__':
    """
    通过main函数调用step17_level
    """
    step17_level()