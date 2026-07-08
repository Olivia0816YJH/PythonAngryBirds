import pygame

class ActionByMulti:
    """
    多张图像运动管理
    """
    def __init__(self, images, is_loop = True):
        self.image_index = 0
        self.is_loop = is_loop
        self.action_images = images
        self.image_count = len(images)

    def get_image(self) -> pygame.surface.Surface:
        """
        获取当前显示图片
        :return:
        """
        current_img = self.action_images[self.image_index]
        self.image_index += 1
        if self.image_index >= len(self.action_images):
            if self.is_loop:
                self.image_index = 0
            else:
                self.image_index -= 1

        return current_img

    def is_end(self) -> bool:
        """
        self.pos_x -= self.radius
        :return: True
        """
        if self.is_loop:
            return False
        else:
            if self.image_index >= self.image_count - 1:
                return True
            else:
                return False
