# 贪食蛇游戏演示版
# 这个版本不需要用户输入，自动模拟蛇的移动和游戏逻辑

import time
import random

class Snake:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.reset()
    
    def reset(self):
        # 初始位置
        self.body = [(self.width // 2, self.height // 2), 
                     (self.width // 2 - 1, self.height // 2), 
                     (self.width // 2 - 2, self.height // 2)]
        self.direction = 'right'
        self.grow = False
    
    def move(self):
        head_x, head_y = self.body[0]
        
        # 根据方向移动蛇头
        if self.direction == 'up':
            new_head = (head_x, head_y - 1)
        elif self.direction == 'down':
            new_head = (head_x, head_y + 1)
        elif self.direction == 'left':
            new_head = (head_x - 1, head_y)
        elif self.direction == 'right':
            new_head = (head_x + 1, head_y)
        
        # 添加新头部
        self.body.insert(0, new_head)
        
        # 如果不需要增长，移除尾部
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
    
    def change_direction(self):
        # 自动改变方向（模拟玩家操作）
        directions = ['up', 'down', 'left', 'right']
        opposite_directions = {
            'up': 'down',
            'down': 'up',
            'left': 'right',
            'right': 'left'
        }
        
        # 排除相反方向
        valid_directions = [d for d in directions if d != opposite_directions[self.direction]]
        
        # 70%的概率继续当前方向，30%的概率随机改变方向
        if random.random() < 0.7:
            return
        
        self.direction = random.choice(valid_directions)
    
    def check_collision(self):
        head = self.body[0]
        
        # 检查边界碰撞
        if (head[0] < 0 or head[0] >= self.width or 
            head[1] < 0 or head[1] >= self.height):
            return True
        
        # 检查自身碰撞
        if head in self.body[1:]:
            return True
        
        return False
    
    def eat_food(self, food_position):
        if self.body[0] == food_position:
            self.grow = True
            return True
        return False

class Food:
    def __init__(self, width, height, snake_body):
        self.width = width
        self.height = height
        self.position = self.generate_position(snake_body)
    
    def generate_position(self, snake_body):
        # 生成不在蛇身上的食物位置
        while True:
            pos = (random.randint(0, self.width - 1), random.randint(0, self.height - 1))
            if pos not in snake_body:
                return pos

class SnakeGame:
    def __init__(self):
        # 使用较小的游戏区域以便更好地展示
        self.width = 15
        self.height = 8
        self.snake = Snake(self.width, self.height)
        self.food = Food(self.width, self.height, self.snake.body)
        self.score = 0
        self.game_over = False
        self.steps = 0
        self.max_steps = 100  # 演示最多运行100步
    
    def update(self):
        if self.game_over or self.steps >= self.max_steps:
            return
        
        # 随机改变方向（模拟玩家操作）
        self.snake.change_direction()
        
        # 移动蛇
        self.snake.move()
        self.steps += 1
        
        # 检查是否吃到食物
        if self.snake.eat_food(self.food.position):
            self.score += 10
            self.food = Food(self.width, self.height, self.snake.body)
        
        # 检查碰撞
        if self.snake.check_collision():
            self.game_over = True
    
    def draw(self):
        # 打印游戏标题
        print("====== 贪食蛇游戏演示 ======")
        print(f"第 {self.steps} 步 | 分数: {self.score}")
        print()
        
        # 创建游戏区域
        grid = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        
        # 放置蛇
        for i, (x, y) in enumerate(self.snake.body):
            if i == 0:
                grid[y][x] = '@'  # 蛇头
            else:
                grid[y][x] = 'O'  # 蛇身
        
        # 放置食物
        fx, fy = self.food.position
        grid[fy][fx] = '*'  # 食物
        
        # 绘制边框
        border_top = '+' + '-' * self.width + '+'
        print(border_top)
        for row in grid:
            print('|' + ''.join(row) + '|')
        print(border_top)
        
        # 显示状态信息
        if self.game_over:
            print("游戏结束!")
        elif self.steps >= self.max_steps:
            print("演示结束!")
        else:
            print(f"蛇的长度: {len(self.snake.body)}")
            print(f"当前方向: {self.snake.direction}")
        
        print("==========================")
        print()
    
    def run(self):
        print("贪食蛇游戏演示开始...")
        print("这个版本会自动模拟蛇的移动，展示游戏的基本逻辑")
        print()
        
        try:
            while not self.game_over and self.steps < self.max_steps:
                # 绘制游戏
                self.draw()
                
                # 更新游戏状态
                self.update()
                
                # 短暂暂停以便观察
                time.sleep(0.5)
            
            # 最终画面
            self.draw()
            print("演示完成!")
            print(f"最终分数: {self.score}")
            print(f"蛇的最终长度: {len(self.snake.body)}")
            print(f"总共运行了 {self.steps} 步")
            
        except Exception as e:
            print(f"发生错误: {e}")

# 游戏逻辑说明
print("贪食蛇游戏逻辑说明:")
print("1. 蛇由头部(@)和身体(O)组成，初始长度为3")
print("2. 蛇会自动移动并随机改变方向")
print("3. 吃到食物(*)后，蛇的长度增加，分数加10")
print("4. 撞到墙壁或自己的身体会导致游戏结束")
print("5. 演示将运行最多100步或直到游戏结束")
print()
print("按Enter键开始演示...")

# 简单的暂停，让用户有时间阅读说明
try:
    input()
except:
    pass  # 忽略输入错误

# 启动游戏演示
game = SnakeGame()
game.run()

# 游戏代码结构说明
print()
print("====== 游戏代码结构 ======")
print("1. Snake类: 管理蛇的状态和行为")
print("   - move(): 移动蛇")
print("   - change_direction(): 改变方向")
print("   - check_collision(): 检查碰撞")
print("   - eat_food(): 检查是否吃到食物")
print()
print("2. Food类: 管理食物的生成和位置")
print("   - generate_position(): 生成新的食物位置")
print()
print("3. SnakeGame类: 游戏主逻辑")
print("   - update(): 更新游戏状态")
print("   - draw(): 绘制游戏画面")
print("   - run(): 游戏主循环")
print()
print("这个演示展示了贪食蛇游戏的核心机制，您可以基于这个框架")
print("添加用户输入控制、改进图形界面或增加更多游戏功能。")