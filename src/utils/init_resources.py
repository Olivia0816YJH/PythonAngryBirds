
import pygame
import pygame.image

BIRD_INFO = []
MATERIAL_INFO = []
PIG_INFO = []
FULL_SLING_IMAGE = None
LEFT_SLING_IMAGE = None
RIGHT_SLING_IMAGE = None

SCREEN_WIDTH = 658
SCREEN_HEIGHT = 370


def init_sub_image(image, positions):
    all_info = []
    for item in positions:
        images = []
        for item_pos in item["image_pos"]:
            print(item_pos)
            sub_image = image.subsurface(item_pos)
            images.append(sub_image)
        item["images"] = images
        all_info.append(item)

    return all_info


def init_material_info():
    material_image_path = "./src/resourses/images/wood.png"
    material_image = pygame.image.load(material_image_path).convert_alpha()
    material_all_info = [
        {
            "name": "wood",  # 对象名称类型
            "shape_name": "rect",  # 形状
            "width": 50,  # 矩形宽度
            "height": 50,  # 矩形高度
            "elasticity": 0.2,  # 弹性
            "friction": 0.8,  # 摩擦力
            "mass": 50,  # 质量
            "collision_type": 1,  # 碰撞类型组
            "moment": 1000,  # 力矩
            "image_pos": [  # 图片位置信息
                (0, 0, 50, 50)
            ]
        }
    ]

    global MATERIAL_INFO
    MATERIAL_INFO = init_sub_image(material_image, material_all_info)


def init_pig_info():
    pig_image_path = "./src/resourses/images/pig_failed.png"
    pig_image = pygame.image.load(pig_image_path).convert_alpha()
    pig_all_info = [
        {
            "name": "pig",
            "shape_name": "circle",
            "radius": 17,
            "elasticity": 0.5,
            "friction": 0.8,
            "mass": 50,
            "collision_type": 2,
            "moment": 1000,
            "image_pos": [
                (0, 0, 35, 35),
                (35, 0, 35, 35),
                (70, 0, 35, 35)
            ]
        }
    ]

    global PIG_INFO
    PIG_INFO = init_sub_image(pig_image, pig_all_info)

    pass


def init_bird_info():
    bird_image_path = "./src/resourses/images/angry_birds.png"
    bird_image = pygame.image.load(bird_image_path).convert_alpha()
    bird_all_info = [
        {
            "name": "redBird",  # 对象名称类型
            "shape_name": "circle",  # 形状
            "radius": 17,  # 如果是圆形包含半径
            "elasticity": 0.95,  # 摩擦力
            "friction": 1,  # 弹性
            "mass": 40,  # 质量
            "collision_type": 0,  # 碰撞类型组
            "moment": 1000,  # 力矩
            "image_pos": [  # 图片位置信息
                (90, 15, 35, 35),
                (128, 15, 35, 35),
                (165, 15, 35, 35),
                (200, 15, 35, 35),
                (236, 15, 35, 35)
            ]
        },
        {
            "name": "blueBird",
            "shape_name": "circle",
            "radius": 12,
            "elasticity": 0.95,
            "friction": 1,
            "mass": 30,
            "moment": 1000,
            "collision_type": 0,
            "image_pos": [
                (107, 66, 25, 25),
                (135, 66, 25, 25),
                (166, 66, 25, 25),
                (200, 66, 25, 25),
                (230, 66, 25, 25)
            ]
        }
    ]

    global BIRD_INFO
    BIRD_INFO = init_sub_image(bird_image, bird_all_info)



def init_sling_info():
    global FULL_SLING_IMAGE
    FULL_SLING_IMAGE = pygame.image.load("./src/resourses/images/sling.png")
    FULL_SLING_IMAGE = pygame.transform.scale(FULL_SLING_IMAGE,
                                              (int(FULL_SLING_IMAGE.get_width() / 2),
                                               int(FULL_SLING_IMAGE.get_height() / 2)))

    sling_image = pygame.image.load("./src/resourses/images/sling-2.png")

    global LEFT_SLING_IMAGE
    global RIGHT_SLING_IMAGE

    LEFT_SLING_IMAGE = sling_image.subsurface((13, 1, 49, 135))
    RIGHT_SLING_IMAGE = sling_image.subsurface((97, 1, 44, 210))
    LEFT_SLING_IMAGE = pygame.transform.scale(LEFT_SLING_IMAGE,
                                              (int(LEFT_SLING_IMAGE.get_width() / 2),
                                               int(LEFT_SLING_IMAGE.get_height() / 2)))
    RIGHT_SLING_IMAGE = pygame.transform.scale(RIGHT_SLING_IMAGE,
                                               (int(RIGHT_SLING_IMAGE.get_width() / 2),
                                                int(RIGHT_SLING_IMAGE.get_height() / 2)))


def get_material_info(name):
    global MATERIAL_INFO
    for item in MATERIAL_INFO:
        if item["name"] == name:
            return item
    return None


def init_all_sprite_info():
    init_bird_info()
    init_material_info()
    init_pig_info()
    init_sling_info()

def get_bird_info(name):
    global BIRD_INFO
    for item in BIRD_INFO:
        if item["name"] == name:
            return item
    return None

def get_sling_image():
    return FULL_SLING_IMAGE, LEFT_SLING_IMAGE, RIGHT_SLING_IMAGE

def get_pig_info(name):
    global PIG_INFO
    for item in PIG_INFO:
        if item["name"] == name:
            return item
    return None
