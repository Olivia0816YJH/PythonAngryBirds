import sys
import pygame

def step2_show_image():
    """
    step2: pygame程序基本结构演示2 - 函数
    :return:
    """
    # 初始化pygame
    pygame.init()
    # 创建游戏的窗口 900 * 506 根据要显示图片的大小设置
    screen = pygame.display.set_mode((900, 506), 0, 32)
     # 创建游戏时钟 Clock对象帮助我们确定程序要以多少最大的帧速率运行
    clock = pygame.time.Clock()
    # 打开图片 并修改像素格式
    background = pygame.image.load("resources/2.png").convert()
    # 程序主结构
    while True:
        # 获取事件 包括键盘，鼠标等输入事件
        for event in pygame.event.get():
            # 关闭事件，进行退出处理
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        # 绘制图片到显示窗口
        screen.blit(background, (0, 0))
        # 每秒显示40帧的频率等待刷新
        clock.tick(40)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()


if __name__ == '__main__':
    """
    通过main函数调用step2_show_image
    """
    step2_show_image()
