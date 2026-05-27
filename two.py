import pygame
import math
import random

# 初始化 Pygame
pygame.init()
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h  # 全屏尺寸
# 也可以固定窗口大小，将下面两行取消注释并注释上面一行
# WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)  # 全屏模式
# screen = pygame.display.set_mode((WIDTH, HEIGHT))  # 窗口模式
pygame.display.set_caption("梦幻粒子爱心")
clock = pygame.time.Clock()

# 颜色常量
BLACK = (0, 0, 0)

# -------------------- 爱心参数方程 (返回标准化的坐标范围) --------------------
def heart_function(t):
    """t 在 0 到 2pi 之间，返回 (x, y) 坐标，范围大致在 [-0.5, 0.5]"""
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t)
    # 缩放至合适大小，这里除以 20 使坐标范围约 [-0.5, 0.5]
    return x / 20, y / 20

# -------------------- 粒子类 --------------------
class Particle:
    def __init__(self, target_x, target_y):
        self.target_x = target_x          # 目标点 x
        self.target_y = target_y          # 目标点 y
        # 初始位置随机偏移一点
        self.x = target_x + random.uniform(-15, 15)
        self.y = target_y + random.uniform(-15, 15)
        self.size = random.uniform(1.5, 3.5)
        # 随机暖色 (红/橙/粉)
        r = random.randint(200, 255)
        g = random.randint(80, 180)
        b = random.randint(120, 220)
        self.color = [r, g, b]
        # 浮动参数：围绕目标点做微小圆周运动
        self.angle = random.uniform(0, 2 * math.pi)
        self.float_speed = random.uniform(0.02, 0.05)
        self.float_radius = random.uniform(5, 12)  # 浮动半径（像素）

    def update(self):
        # 围绕目标点做圆周浮动
        self.angle += self.float_speed
        offset_x = math.cos(self.angle) * self.float_radius
        offset_y = math.sin(self.angle) * self.float_radius
        # 逐渐向目标点+偏移靠拢（加入缓动效果）
        self.x += (self.target_x + offset_x - self.x) * 0.05
        self.y += (self.target_y + offset_y - self.y) * 0.05

    def draw(self, surface):
        # 绘制粒子（带一点光晕效果，通过绘制多个同心圆模拟）
        for i in range(3):
            alpha = 100 - i * 30
            if alpha <= 0:
                continue
            color = (*self.color, alpha)  # 带透明度的颜色
            radius = self.size + i * 2
            # 创建临时表面来绘制透明圆（pygame 需要特殊处理透明度）
            # 这里简化：直接画实心圆，但用更亮的颜色模拟光晕（简单起见）
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), int(radius))
        # 绘制核心点（更亮）
        pygame.draw.circle(surface, (255, 255, 255), (int(self.x), int(self.y)), int(self.size-0.5))

# -------------------- 星星类 --------------------
class Star:
    def __init__(self, width, height):
        self.x = random.randint(0, width)
        self.y = random.randint(0, height)
        self.base_brightness = random.randint(100, 255)
        self.brightness = self.base_brightness
        self.speed = random.uniform(0.5, 2)  # 闪烁速度
        self.radius = random.uniform(1, 2.5)

    def update(self):
        # 正弦变化亮度，实现闪烁
        self.brightness = self.base_brightness + 50 * math.sin(pygame.time.get_ticks() * 0.001 * self.speed)
        if self.brightness > 255:
            self.brightness = 255
        elif self.brightness < 50:
            self.brightness = 50

    def draw(self, surface):
        color = (int(self.brightness), int(self.brightness), int(self.brightness))
        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), int(self.radius))

# -------------------- 初始化 --------------------
def create_particles(center_x, center_y, scale, count=500):
    particles = []
    for i in range(count):
        t = (i / count) * 2 * math.pi
        x, y = heart_function(t)
        target_x = center_x + x * scale
        target_y = center_y - y * scale  # 注意屏幕 y 轴向下
        particles.append(Particle(target_x, target_y))
    return particles

def create_stars(num=200):
    return [Star(WIDTH, HEIGHT) for _ in range(num)]

# 设置爱心参数
center_x, center_y = WIDTH // 2, HEIGHT // 2 - 50  # 爱心中心稍微偏上，留出文字空间
scale = min(WIDTH, HEIGHT) * 0.35  # 爱心大小
particles = create_particles(center_x, center_y, scale, count=600)
stars = create_stars(300)

# 字体设置（尝试使用常见中文字体，如果失败则使用默认字体）
font_names = ['SimHei', 'Microsoft YaHei', 'STSong', 'SimSun', 'Arial']
font = None
for name in font_names:
    try:
        font = pygame.font.SysFont(name, 72)
        break
    except:
        continue
if font is None:
    font = pygame.font.Font(None, 72)  # 默认字体

# 主循环
running = True
message = "✨ 我爱你 ✨"  # 可修改为你想要的文字
text_color = (255, 200, 220)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:  # 按 ESC 退出全屏
                running = False
            if event.key == pygame.K_SPACE:   # 按空格重置粒子（增加趣味）
                particles = create_particles(center_x, center_y, scale, count=600)

    # 更新星星（闪烁）
    for star in stars:
        star.update()

    # 更新粒子
    for p in particles:
        p.update()

    # 绘制
    screen.fill(BLACK)

    # 绘制星星
    for star in stars:
        star.draw(screen)

    # 绘制粒子
    for p in particles:
        p.draw(screen)

    # 绘制文字（带阴影效果）
    text_surface = font.render(message, True, text_color)
    text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT - 150))
    # 绘制阴影
    shadow_surface = font.render(message, True, (80, 40, 60))
    shadow_rect = shadow_surface.get_rect(center=(WIDTH//2 + 4, HEIGHT - 146))
    screen.blit(shadow_surface, shadow_rect)
    screen.blit(text_surface, text_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()