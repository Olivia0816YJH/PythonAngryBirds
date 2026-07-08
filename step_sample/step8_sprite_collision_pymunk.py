import sys

import pygame.image
import pymunk as pm


from step_sample.active_pm_bird import ActivePmBird

from src.utils.pm_utils import to_pymunk
from step_sample.wood import Wood

def post_solve_wood(arbiter, space, data):
    count = len(arbiter.shapes)
    #print(count)
    print("")
    if arbiter.shapes[1] == data["wood"][0].shape:
        print("碰撞了第一个木头")

def step8_sprite_collision_pymunk():
    """
    step8: 采用pygame实现碰撞的演示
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
    background = pygame.image.load("./resources/welcome.png").convert()
    # 精灵
    bird = ActivePmBird("./resources/angry_birds.png", 20, 300, space, screen)

    wood1 = Wood("horizontal", (100, 100), space, screen)
    wood2 = Wood("vertical", (110, 120),  space, screen)
    wood3 = Wood("vertical", (350, 150),  space, screen)
    wood4 = Wood("vertical", (200, 150), space, screen)

    wood_group = pygame.sprite.Group()
    wood_group.add(wood2)
    wood_group.add(wood3)
    wood_group.add(wood4)

    handler = space.add_collision_handler(2, 2)
    handler.data["wood"] = [wood1, wood2, wood3]
    handler.post_solve = post_solve_wood


    x, y = to_pymunk(658, 370, screen)
    static_body = space.static_body
    static_lines = [pm.Segment(static_body, (0.0, y), (x, y), 0.0)]
    for line in static_lines:
        line.elasticity = 0.95
        line.friction = 1
        line.collision_type = 1
    space.add(*static_lines)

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
        bird.run()
        wood1.run()
        for wood in wood_group:
            wood.run()

        pygame.sprite.spritecollide(bird, wood_group, True)

        # 通过时钟对象指定循环频率
        clock.tick(40)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()

        space.step(1.0/40.0)


if __name__ == '__main__':
    """
    通过main函数调用step7_sprite_collision_pygame
    """
    step8_sprite_collision_pymunk()