import sys

import pygame.image
import pymunk as pm


from step_sample.active_pm_bird import ActivePmBird

from src.utils.pm_utils import to_pymunk
from step_sample.wood import Wood


def step6_show_pm_bird_bonder():
    """
    重力环境下小鸟和木头
    :return:
    """
    # 初始化pygame
    pygame.init()
    # 创建游戏时钟 Clock对象帮助我们确定程序要以多少最大的帧速率运行
    clock = pygame.time.Clock()
    # 创建游戏的窗口 900 * 506 根据要显示图片的大小设置
    screen = pygame.display.set_mode((658, 370), 0, 32)

    space = pm.Space()
    space.gravity = (0.0, -900.0)
    # 加载图片文件
    background_surface = pygame.image.load("./resources/welcome.png").convert()
    # 获取角色图片数组
    bird = ActivePmBird("./resources/angry_birds.png",20,20,space,screen)
    wood1 = Wood("vertical", (100,100), space, screen)

    x, y = to_pymunk(658, 370, screen)
    static_body = space.static_body
    static_lines = [pm.Segment(static_body, (0.0, y), (x, y), 0)]
    for line in static_lines:
        line.elasticity = 0.95
        line.friction = 1
        line.collision_type = 1

    space.add(*static_lines)
    # 程序主结构
    while True:
        # 获取事件 包括键盘，鼠标等输入事件
        for event in pygame.event.get():
            # 关闭事件，进行退出处理
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        # 绘制图片到显示窗口
        screen.blit(background_surface, (0, 0))
        bird.run()
        # 每秒显示40帧的频率等待刷新
        clock.tick(40)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()

        space.step(1.0/40.0)


if __name__ == '__main__':
    """
    通过main函数调用step5_show_active_bird_by_class
    """
    step6_show_pm_bird_bonder()
