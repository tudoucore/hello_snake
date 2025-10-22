import os
import time
import random
import msvcrt  # Windows平台获取按键输入的模块

# 游戏常量
WIDTH = 40
HEIGHT = 20
SNAKE_CHAR = 'O'
HEAD_CHAR = '@'
FOOD_CHAR = '*'
WALL_CHAR = '#'
EMPTY_CHAR = ' '

# 方向定义
UP = 'w'
DOWN = 's'
LEFT = 'a'
RIGHT = 'd'
QUIT = 'q'
PAUSE = 'p'

class SnakeGame:
    def __init__(self):
        self.reset()
    
    def reset(self):
        # 初始蛇的位置
        self.snake = [(WIDTH // 2, HEIGHT // 2), 
                      (WIDTH // 2 - 1, HEIGHT // 2), 
                      (WIDTH // 2 - 2, HEIGHT // 2)]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.paused = False
    
    def generate_food(self):
        # 随机生成食物位置，确保不在蛇身上
        while True:
            food = (random.randint(1, WIDTH - 2), random.randint(1, HEIGHT - 2))
            if food not in self.snake:
                return food
    
    def update(self):
        if self.paused or self.game_over:
            return
        
        # 更新方向
        self.direction = self.next_direction
        
        # 获取蛇头位置
        head_x, head_y = self.snake[0]
        
        # 根据方向移动蛇头
        if self.direction == UP:
            new_head = (head_x, head_y - 1)
        elif self.direction == DOWN:
            new_head = (head_x, head_y + 1)
        elif self.direction == LEFT:
            new_head = (head_x - 1, head_y)
        elif self.direction == RIGHT:
            new_head = (head_x + 1, head_y)
        
        # 检查是否撞到墙
        if new_head[0] <= 0 or new_head[0] >= WIDTH - 1 or \
           new_head[1] <= 0 or new_head[1] >= HEIGHT - 1:
            self.game_over = True
            return
        
        # 检查是否撞到自己
        if new_head in self.snake:
            self.game_over = True
            return
        
        # 移动蛇
        self.snake.insert(0, new_head)
        
        # 检查是否吃到食物
        if new_head == self.food:
            self.score += 10
            self.food = self.generate_food()
        else:
            # 如果没吃到食物，移除尾部
            self.snake.pop()
    
    def handle_input(self):
        if msvcrt.kbhit():
            key = msvcrt.getch().decode('utf-8').lower()
            
            if key == QUIT:
                return QUIT
            elif key == PAUSE:
                self.paused = not self.paused
                return None
            elif key in [UP, DOWN, LEFT, RIGHT]:
                # 确保不能直接回头（180度转向）
                if (key == UP and self.direction != DOWN) or \
                   (key == DOWN and self.direction != UP) or \
                   (key == LEFT and self.direction != RIGHT) or \
                   (key == RIGHT and self.direction != LEFT):
                    self.next_direction = key
            elif key == 'r' and self.game_over:
                self.reset()
        return None
    
    def draw(self):
        # 清屏
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # 创建游戏区域
        board = [[WALL_CHAR if x == 0 or x == WIDTH - 1 or y == 0 or y == HEIGHT - 1 else EMPTY_CHAR 
                 for x in range(WIDTH)] for y in range(HEIGHT)]
        
        # 放置蛇
        for i, (x, y) in enumerate(self.snake):
            if i == 0:
                board[y][x] = HEAD_CHAR  # 蛇头
            else:
                board[y][x] = SNAKE_CHAR  # 蛇身
        
        # 放置食物
        fx, fy = self.food
        board[fy][fx] = FOOD_CHAR
        
        # 打印游戏区域
        print('\n'.join([''.join(row) for row in board]))
        
        # 显示分数
        print(f"分数: {self.score}")
        
        # 显示状态信息
        if self.paused:
            print("游戏暂停 - 按P继续")
        elif self.game_over:
            print("游戏结束! 按R重新开始，按Q退出")
        else:
            print("按WASD控制方向，P暂停，Q退出")
    
    def run(self):
        while True:
            # 处理输入
            action = self.handle_input()
            if action == QUIT:
                break
            
            # 更新游戏状态
            self.update()
            
            # 绘制游戏
            self.draw()
            
            # 控制游戏速度
            time.sleep(0.1)
        
        print("游戏已退出")

if __name__ == "__main__":
    print("ASCII贪食蛇游戏")
    print("----------------")
    print("使用WASD键控制方向")
    print("按P暂停游戏")
    print("按Q退出游戏")
    print("游戏结束后按R重新开始")
    print("\n按任意键开始游戏...")
    
    # 等待用户按键开始
    msvcrt.getch()
    
    # 启动游戏
    game = SnakeGame()
    game.run()