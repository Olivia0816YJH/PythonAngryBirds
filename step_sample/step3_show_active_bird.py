import sys 
import pygame.image


def load_bird_images2():
    """
    通过图片子图加载动作图像
    """

    # 图片加载
    image_file_path = "./resources/angry_birds.png"
    image = pygame.image.load(image_file_path).convert_alpha()
    actor_images = []

    x = 90
    y = 18
    w = 30
    h = 30
    for i in range(0, 6):  # 循环i取值：0-5
        sub_image = image.subsurface((x, y, w, h))
        # 放入数组
        actor_images.append(sub_image)
        x += w
    return actor_images



def step3_show_active_bird():
    """
    step3: 显示动态的小鸟
    :return:
    """
    # 初始化pygame
    pygame.init()
    # 创建游戏时钟 Clock对象帮助我们确定程序要以多少最大的帧速率运行
    clock = pygame.time.Clock()
    # 创建游戏的窗口 900 * 506 根据要显示图片的大小设置
    screen = pygame.display.set_mode((900, 506), 0, 32)
    # 加载图片文件
    background_surface = pygame.image.load("resources/welcome.png").convert()
    # 获取角色图片数组
    actor_bird_images = load_bird_images2()
    no = 0
    # 程序主结构
    while True:
        # 获取事件 包括键盘，鼠标等输入事件
        for event in pygame.event.get():
            # 关闭事件，进行退出处理
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        # 绘制图片到显示窗口
        screen.blit(background_surface,(0, 0))
        # 显示角色在（200，200）的位置
        screen.blit(actor_bird_images[no], (200, 100))
        # 每秒显示40帧的频率等待刷新
        clock.tick(40)
        # 调用flip方法更新显示,也可以使用update方法
        pygame.display.flip()
        # 图片显示序号变量循环处理
        no += 1
        if no >= 5:
            no = 0


if __name__ == '__main__':
    """
    通过main函数调用step3_show_active_bird
    """
    step3_show_active_bird()
