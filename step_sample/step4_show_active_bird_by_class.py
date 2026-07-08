import sys
import pygame.image

from step_sample.active_bird import ActiveBird


def step4_show_active_bird_by_class():
    """
    通过类调用的方式实现小鸟的条约
    :return:
    """
    # 初始化pygame
    pygame.init()
    # 创建游戏时钟 Clock对象帮助我们确定程序要以多少最大的帧速率运行
    clock = pygame.time.Clock()
    # 创建游戏的窗口 900 * 506 根据要显示图片的大小设置
    screen = pygame.display.set_mode((658, 370), 0, 32)
    # 加载图片文件
    background_surface = pygame.image.load("./resources/welcome.png").convert()
    # 获取角色图片数组
    bird = ActiveBird("./resources/angry_birds.png",20,300,screen)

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


if __name__ == '__main__':
    """
    通过main函数调用step4_show_active_bird_by_class
    """
    step4_show_active_bird_by_class()
