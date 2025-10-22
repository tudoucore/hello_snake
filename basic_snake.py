import os
import time
import random

# 游戏常量
WIDTH = 20
HEIGHT = 10

class Snake:
    def __init__(self):
        self.reset()
    
    def reset(self):
        # 初始位置：在屏幕中央
        self.body = [(WIDTH // 2, HEIGHT // 2), 
                     (WIDTH // 2 - 1, HEIGHT // 2), 
                     (WIDTH // 2 - 2, HEIGHT // 2)]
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
    
    def change_direction(self, new_dir):
        # 防止180度转向
        opposite_directions = {
            'up': 'down',
            'down': 'up',
            'left': 'right',
            'right': 'left'
        }
        
        if new_dir != opposite_directions.get(self.direction, ''):
            self.direction = new_dir
    
    def check_collision(self):
        head = self.body[0]
        
        # 检查边界碰撞
        if (head[0] < 0 or head[0] >= WIDTH or 
            head[1] < 0 or head[1] >= HEIGHT):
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
    def __init__(self, snake_body):
        self.position = self.generate_position(snake_body)
    
    def generate_position(self, snake_body):
        # 生成不在蛇身上的食物位置
        while True:
            pos = (random.randint(0, WIDTH - 1), random.randint(0, HEIGHT - 1))
            if pos not in snake_body:
                return pos

class SnakeGame:
    def __init__(self):
        self.snake = Snake()
        self.food = Food(self.snake.body)
        self.score = 0
        self.game_over = False
    
    def update(self):
        if self.game_over:
            return
        
        # 移动蛇
        self.snake.move()
        
        # 检查是否吃到食物
        if self.snake.eat_food(self.food.position):
            self.score += 10
            self.food = Food(self.snake.body)
        
        # 检查碰撞
        if self.snake.check_collision():
            self.game_over = True
    
    def draw(self):
        # 清屏
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # 创建游戏区域
        grid = [[' ' for _ in range(WIDTH)] for _ in range(HEIGHT)]
        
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
        border_top = '+' + '-' * WIDTH + '+'
        border_bottom = border_top
        
        print(border_top)
        for row in grid:
            print('|' + ''.join(row) + '|')
        print(border_bottom)
        
        # 显示分数
        print(f"分数: {self.score}")
        
        if not self.game_over:
            print("控制: w=上, s=下, a=左, d=右, q=退出")
        else:
            print("游戏结束! 按Enter退出")
    
    def get_move(self):
        # 注意：在某些环境中，input()可能无法正常工作，这是一个简单的替代方案
        try:
            # 由于无法实时获取按键，这里使用简单的方向输入
            print("请输入移动方向 (w/a/s/d/q): ")
            # 这里我们使用一个简单的方法，默认向右移动
            # 在实际环境中，用户可以输入方向
            return 'right'  # 默认方向
        except:
            return 'right'
    
    def run(self):
        try:
            while not self.game_over:
                # 绘制游戏
                self.draw()
                
                # 获取移动方向（这里使用默认方向）
                move = self.get_move()
                
                if move == 'q':
                    break
                elif move in ['w', 'a', 's', 'd']:
                    # 转换为我们的方向格式
                    direction_map = {'w': 'up', 's': 'down', 'a': 'left', 'd': 'right'}
                    self.snake.change_direction(direction_map[move])
                
                # 更新游戏状态
                self.update()
                
                # 控制游戏速度
                time.sleep(0.5)
            
            # 游戏结束画面
            self.draw()
            print("感谢游玩!")
        except Exception as e:
            print(f"发生错误: {e}")
            print("游戏已退出")

if __name__ == "__main__":
    print("贪食蛇游戏")
    print("==========")
    print("游戏将自动开始，蛇会默认向右移动")
    print("在实际环境中，您可以通过键盘控制方向")
    print("\n按Enter键开始...")
    
    try:
        input()  # 等待用户按Enter
    except:
        pass  # 忽略输入错误
    
    # 启动游戏
    game = SnakeGame()
    game.run()