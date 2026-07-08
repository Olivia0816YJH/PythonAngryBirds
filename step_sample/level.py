from step_sample import Pig
from step_sample import Polygon


class Level:
    """
    关卡管理类
    负责管理关卡数据、加载和重置关卡
    """

    # 关卡数据：每个关卡包含 pigs、columns、beams 的位置信息
    LEVEL_DATA = {
        0: {
            "birds": 3,
            "one_star": 10000,
            "two_star": 30000,
            "three_star": 50000,
            "pigs": [
                (500, 200),
            ],
            "columns": [
                {"pos": (450, 130), "length": 20, "height": 100},
                {"pos": (550, 130), "length": 20, "height": 100},
            ],
            "beams": [
                {"pos": (500, 195), "length": 120, "height": 15},
            ],
        },
        1: {
            "birds": 4,
            "one_star": 15000,
            "two_star": 40000,
            "three_star": 70000,
            "pigs": [
                (550, 200),
                (650, 200),
            ],
            "columns": [
                {"pos": (500, 130), "length": 20, "height": 100},
                {"pos": (600, 130), "length": 20, "height": 100},
                {"pos": (700, 130), "length": 20, "height": 100},
            ],
            "beams": [
                {"pos": (550, 195), "length": 120, "height": 15},
                {"pos": (650, 195), "length": 120, "height": 15},
            ],
        },
        2: {
            "birds": 5,
            "one_star": 20000,
            "two_star": 50000,
            "three_star": 90000,
            "pigs": [
                (500, 200),
                (600, 200),
                (550, 330),
            ],
            "columns": [
                {"pos": (450, 130), "length": 20, "height": 100},
                {"pos": (550, 130), "length": 20, "height": 100},
                {"pos": (650, 130), "length": 20, "height": 100},
                {"pos": (500, 260), "length": 20, "height": 100},
                {"pos": (600, 260), "length": 20, "height": 100},
            ],
            "beams": [
                {"pos": (500, 195), "length": 120, "height": 15},
                {"pos": (600, 195), "length": 120, "height": 15},
                {"pos": (550, 325), "length": 120, "height": 15},
            ],
        },
    }

    def __init__(self, pigs, columns, beams, space):
        """
        初始化关卡管理器
        :param pigs: 猪列表（外部引用）
        :param columns: 柱子列表（外部引用）
        :param beams: 横梁列表（外部引用）
        :param space: pymunk 物理空间
        """
        self.pigs = pigs
        self.columns = columns
        self.beams = beams
        self.space = space

        self.number = 0           # 当前关卡编号
        self.number_of_birds = 0  # 剩余小鸟数量
        self.one_star = 10000     # 一星分数阈值
        self.two_star = 30000     # 二星分数阈值
        self.three_star = 50000   # 三星分数阈值

    def load_level(self):
        """
        加载当前关卡
        清空现有对象并根据关卡数据创建新的猪、柱子和横梁
        """
        # 清空现有列表
        self.pigs.clear()
        self.columns.clear()
        self.beams.clear()

        # 获取当前关卡数据，如果没有则使用默认数据
        level_data = self.LEVEL_DATA.get(self.number, self.LEVEL_DATA[0])

        self.number_of_birds = level_data["birds"]
        self.one_star = level_data["one_star"]
        self.two_star = level_data["two_star"]
        self.three_star = level_data["three_star"]

        # 创建猪
        for x, y in level_data["pigs"]:
            pig = Pig(x, y, self.space)
            self.pigs.append(pig)

        # 创建柱子
        for col_data in level_data["columns"]:
            polygon = Polygon(
                col_data["pos"],
                col_data["length"],
                col_data["height"],
                self.space
            )
            self.columns.append(polygon)

        # 创建横梁
        for beam_data in level_data["beams"]:
            polygon = Polygon(
                beam_data["pos"],
                beam_data["length"],
                beam_data["height"],
                self.space
            )
            self.beams.append(polygon)
