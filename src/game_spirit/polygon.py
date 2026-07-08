import pymunk as pm
from pymunk import Vec2d
import pygame
import math


class Polygon:
    def __init__(self, pos, length, height, space, mass=5.0):
        moment = 1000
        body = pm.Body(mass, moment)
        body.position = Vec2d(pos)
        shape = pm.Poly.create_box(body, (length, height))
        shape.color = (0, 0, 255)
        shape.friction = 0.5
        shape.collision_type = 2
        space.add(body, shape)
        self.body = body
        self.shape = shape
        wood = pygame.image.load("./images/wood.png").convert_alpha()
        wood2 = pygame.image.load("./images/wood2.png").convert_alpha()
        rect = pygame.Rect(251, 357, 86, 22)
        self.beam_image = wood.subsurface(rect).copy()
        rect = pygame.Rect(16, 252, 22, 84)
        self.column_image = wood2.subsurface(rect).copy()

    def to_pygame(self, p):
        """Convert pymunk to pygame coordinates"""
        # pygame右边x轴，下边y轴
        return int(p.x), int(-p.y+600)

    def draw_poly(self, element, screen):
        """Draw beams and columns"""
        # 梁横 柱竖
        poly = self.shape
        ps = poly.get_vertices()
        ps.append(ps[0])
        ps = map(self.to_pygame, ps)
        ps = list(ps)
        color = (255, 0, 0)
        pygame.draw.lines(screen, color, False, ps)

        # ========== 绘制横梁 ==========
        if element == 'beams':
            # 获取木块中心点物理坐标
            p = poly.body.position

            p = Vec2d(self.to_pygame(p))
            # 物理弧度转角度，+180修正贴图翻转问题
            angle_degrees = math.degrees(poly.body.angle) + 180
            # 根据刚体旋转角度旋转横梁贴图
            rotated_logo_img = pygame.transform.rotate(self.beam_image, angle_degrees)
            # 计算旋转后图片的中心点偏移
            offset = Vec2d(rotated_logo_img.get_size()) / 2.

            p = p - offset
            np = p
            # 把旋转后的木头贴图绘制到窗口
            screen.blit(rotated_logo_img, (np.x, np.y))

        # ========== 绘制立柱 ==========
        if element == 'columns':

            p = poly.body.position
            p = Vec2d(self.to_pygame(p))
            angle_degrees = math.degrees(poly.body.angle) + 180
            rotated_logo_img = pygame.transform.rotate(self.column_image, angle_degrees)
            offset = Vec2d(rotated_logo_img.get_size()) / 2.
            p = p - offset
            np = p
            screen.blit(rotated_logo_img, (np.x, np.y))
