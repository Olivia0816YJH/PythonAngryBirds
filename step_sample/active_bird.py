import pygame.sprite

from step_sample.action_muti_image import ActionByMultiImage


class ActiveBird(pygame.sprite.Sprite):
    """
    欢迎界面
    """
    pos_x = 20
    pos_y = 300
    step = 10
    image_width = 30
    image_height = 30

    image_start_x = 90
    image_start_y =18
    action = None

    # 抛物线
    speed_x = 5  # 水平匀速
    speed_y = 20

    def __init__(self, image_path: str, pos_x, pos_y, surface):
        super(ActiveBird, self).__init__()
        self.image_width = 30
        self.image_height = 30
        self.image_file_path = image_path
        self.image_start_x = 90
        self.image_start_y = 18
        self.surface = surface

        self.action = ActionByMultiImage(image_path, self.image_start_x, self.image_start_y,
                                    self.image_width, self.image_height, 1,
                                    4, True)

        self.init_x = pos_x
        self.init_y = pos_y

        self.pos_x = self.init_x
        self.pos_y = self.init_y

        """
        当前小鸟的基础属性
        """
        self.rect = pygame.Rect(self.pos_x, self.pos_y, self.image_width, self.image_height)

    def move(self):
        if self.pos_x >= 658:
            self.pos_x = self.init_x
            self.pos_y = self.init_y
            return

        self.pos_x += self.speed_x
        self.pos_y -= self.speed_y
        self.step -= 4
        if self.speed_y <= -20:
            self.speed_y = 20
            self.pos_y = self.init_y

    def run(self):
        """
        运行并绘制
        """
        current_image = self.action.get_image()
        self.surface.blit(current_image, (self.pos_x, self.pos_y))
        self.move()