import random
import sys

try:
    # 尝试导入pygame
    import pygame
    pygame_available = True
    
    # 初始化pygame
    pygame.init()
    
    # 游戏常量
    WIDTH, HEIGHT = 800, 600
    GRID_SIZE = 20
    GRID_WIDTH = WIDTH // GRID_SIZE
    GRID_HEIGHT = HEIGHT // GRID_SIZE
    
    # 颜色定义
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    
    # 方向定义
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)
    
    # 创建游戏窗口
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("贪食蛇游戏")
    
    # 游戏时钟
    clock = pygame.time.Clock()
    
    # 字体设置
    font = pygame.font.SysFont("SimHei", 30)
except ImportError:
    # 如果pygame不可用，使用turtle模块（Python标准库）
    pygame_available = False
    import turtle
    import time
    
    # turtle窗口设置
    WIDTH, HEIGHT = 800, 600
    GRID_SIZE = 20
    GRID_WIDTH = WIDTH // GRID_SIZE
    GRID_HEIGHT = HEIGHT // GRID_SIZE
    
    # 方向定义
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"
    
    # 创建游戏窗口
    wn = turtle.Screen()
    wn.title("贪食蛇游戏 (使用Turtle)")
    wn.bgcolor("black")
    wn.setup(width=WIDTH, height=HEIGHT)
    wn.tracer(0)  # 关闭窗口自动刷新

if pygame_available:
    class Snake:
        def __init__(self):
            self.reset()
        
        def reset(self):
            # 初始位置和长度
            self.length = 3
            self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
            self.direction = RIGHT
            self.last_direction = self.direction
            self.score = 0
        
        def get_head_position(self):
            return self.positions[0]
        
        def turn(self, new_direction):
            # 防止直接回头（180度转向）
            if (new_direction[0] * -1, new_direction[1] * -1) == self.last_direction:
                return
            self.direction = new_direction
        
        def move(self):
            head = self.get_head_position()
            x, y = self.direction
            new_x = (head[0] + x) % GRID_WIDTH
            new_y = (head[1] + y) % GRID_HEIGHT
            new_head = (new_x, new_y)
            
            # 检查是否撞到自己
            if new_head in self.positions[1:]:
                return False
            
            self.positions.insert(0, new_head)
            self.last_direction = self.direction
            
            # 如果没有吃到食物，移除尾部
            if len(self.positions) > self.length:
                self.positions.pop()
            
            return True
        
        def draw(self, surface):
            for p in self.positions:
                rect = pygame.Rect((p[0] * GRID_SIZE, p[1] * GRID_SIZE), (GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(surface, GREEN, rect)
                pygame.draw.rect(surface, WHITE, rect, 1)  # 边框
            
            # 突出显示头部
            head_rect = pygame.Rect((self.positions[0][0] * GRID_SIZE, self.positions[0][1] * GRID_SIZE), (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(surface, BLUE, head_rect)
else:
    class Snake:
        def __init__(self):
            self.reset()
        
        def reset(self):
            # 创建蛇的各个部分
            self.segments = []
            self.length = 3
            self.direction = RIGHT
            self.last_direction = self.direction
            self.score = 0
            
            # 清除之前的线段
            for segment in self.segments:
                segment.clear()
                segment.hideturtle()
            self.segments.clear()
            
            # 创建头部
            head = turtle.Turtle()
            head.speed(0)
            head.shape("square")
            head.color("blue")
            head.penup()
            head.goto(0, 0)
            self.segments.append(head)
            
            # 创建身体部分
            for i in range(1, self.length):
                segment = turtle.Turtle()
                segment.speed(0)
                segment.shape("square")
                segment.color("green")
                segment.penup()
                segment.goto(-i * GRID_SIZE, 0)
                self.segments.append(segment)
        
        def get_head_position(self):
            head = self.segments[0]
            return (int(head.xcor() / GRID_SIZE), int(head.ycor() / GRID_SIZE))
        
        def turn(self, new_direction):
            # 防止直接回头（180度转向）
            if (new_direction == UP and self.last_direction == DOWN) or \
               (new_direction == DOWN and self.last_direction == UP) or \
               (new_direction == LEFT and self.last_direction == RIGHT) or \
               (new_direction == RIGHT and self.last_direction == LEFT):
                return
            self.direction = new_direction
        
        def move(self):
            # 移动身体部分
            for i in range(len(self.segments) - 1, 0, -1):
                x = self.segments[i - 1].xcor()
                y = self.segments[i - 1].ycor()
                self.segments[i].goto(x, y)
            
            # 移动头部
            head = self.segments[0]
            if self.direction == UP:
                head.sety(head.ycor() + GRID_SIZE)
            elif self.direction == DOWN:
                head.sety(head.ycor() - GRID_SIZE)
            elif self.direction == LEFT:
                head.setx(head.xcor() - GRID_SIZE)
            elif self.direction == RIGHT:
                head.setx(head.xcor() + GRID_SIZE)
            
            # 边界检查（环绕）
            if head.xcor() > WIDTH / 2 - GRID_SIZE:
                head.setx(-WIDTH / 2 + GRID_SIZE)
            elif head.xcor() < -WIDTH / 2 + GRID_SIZE:
                head.setx(WIDTH / 2 - GRID_SIZE)
            elif head.ycor() > HEIGHT / 2 - GRID_SIZE:
                head.sety(-HEIGHT / 2 + GRID_SIZE)
            elif head.ycor() < -HEIGHT / 2 + GRID_SIZE:
                head.sety(HEIGHT / 2 - GRID_SIZE)
            
            # 更新最后的方向
            self.last_direction = self.direction
            
            # 检查是否撞到自己
            head_x, head_y = self.get_head_position()
            for segment in self.segments[1:]:
                seg_x, seg_y = int(segment.xcor() / GRID_SIZE), int(segment.ycor() / GRID_SIZE)
                if head_x == seg_x and head_y == seg_y:
                    return False
            
            return True
        
        def grow(self):
            # 添加新的身体部分
            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color("green")
            new_segment.penup()
            
            # 获取尾部位置
            tail = self.segments[-1]
            new_segment.goto(tail.xcor(), tail.ycor())
            
            self.segments.append(new_segment)
            self.length += 1

if pygame_available:
    class Food:
        def __init__(self, snake_positions):
            self.position = (0, 0)
            self.randomize_position(snake_positions)
        
        def randomize_position(self, snake_positions):
            # 确保食物不会出现在蛇身上
            while True:
                self.position = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
                if self.position not in snake_positions:
                    break
        
        def draw(self, surface):
            rect = pygame.Rect((self.position[0] * GRID_SIZE, self.position[1] * GRID_SIZE), (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(surface, RED, rect)
            pygame.draw.rect(surface, WHITE, rect, 1)  # 边框
else:
    class Food:
        def __init__(self, snake):
            self.turtle = turtle.Turtle()
            self.turtle.speed(0)
            self.turtle.shape("circle")
            self.turtle.color("red")
            self.turtle.penup()
            self.randomize_position(snake)
        
        def randomize_position(self, snake):
            # 确保食物不会出现在蛇身上
            while True:
                x = random.randint(-(WIDTH//2 - GRID_SIZE)//GRID_SIZE, (WIDTH//2 - GRID_SIZE)//GRID_SIZE) * GRID_SIZE
                y = random.randint(-(HEIGHT//2 - GRID_SIZE)//GRID_SIZE, (HEIGHT//2 - GRID_SIZE)//GRID_SIZE) * GRID_SIZE
                
                # 检查是否与蛇重叠
                collision = False
                for segment in snake.segments:
                    if segment.distance(x, y) < GRID_SIZE - 1:
                        collision = True
                        break
                
                if not collision:
                    self.turtle.goto(x, y)
                    break
        
        def get_position(self):
            return (int(self.turtle.xcor() / GRID_SIZE), int(self.turtle.ycor() / GRID_SIZE))
        
        def hide(self):
            self.turtle.hideturtle()
        
        def show(self):
            self.turtle.showturtle()

if pygame_available:
    class Game:
        def __init__(self):
            self.snake = Snake()
            self.food = Food(self.snake.positions)
            self.game_over = False
            self.paused = False
        
        def handle_events(self):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if self.game_over:
                        if event.key == pygame.K_r:
                            self.reset()
                        elif event.key == pygame.K_q:
                            pygame.quit()
                            sys.exit()
                    else:
                        if event.key == pygame.K_p:
                            self.paused = not self.paused
                        elif event.key == pygame.K_UP:
                            self.snake.turn(UP)
                        elif event.key == pygame.K_DOWN:
                            self.snake.turn(DOWN)
                        elif event.key == pygame.K_LEFT:
                            self.snake.turn(LEFT)
                        elif event.key == pygame.K_RIGHT:
                            self.snake.turn(RIGHT)
        
        def update(self):
            if not self.game_over and not self.paused:
                # 移动蛇
                if not self.snake.move():
                    self.game_over = True
                
                # 检查是否吃到食物
                if self.snake.get_head_position() == self.food.position:
                    self.snake.length += 1
                    self.snake.score += 10
                    self.food.randomize_position(self.snake.positions)
        
        def draw(self, surface):
            surface.fill(BLACK)
            self.snake.draw(surface)
            self.food.draw(surface)
            
            # 显示分数
            score_text = font.render(f"分数: {self.snake.score}", True, WHITE)
            surface.blit(score_text, (10, 10))
            
            # 显示暂停状态
            if self.paused:
                pause_text = font.render("暂停中 - 按P继续", True, WHITE)
                text_rect = pause_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
                surface.blit(pause_text, text_rect)
            
            # 显示游戏结束画面
            if self.game_over:
                over_text = font.render("游戏结束!", True, RED)
                score_text = font.render(f"最终分数: {self.snake.score}", True, WHITE)
                restart_text = font.render("按R重新开始，按Q退出", True, WHITE)
                
                over_rect = over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
                score_rect = score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
                restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
                
                surface.blit(over_text, over_rect)
                surface.blit(score_text, score_rect)
                surface.blit(restart_text, restart_rect)
            
            # 显示操作说明
            if not self.game_over:
                help_text1 = font.render("方向键控制蛇移动", True, WHITE)
                help_text2 = font.render("P键暂停游戏", True, WHITE)
                surface.blit(help_text1, (WIDTH - 250, 10))
                surface.blit(help_text2, (WIDTH - 200, 50))
            
            pygame.display.update()
        
        def reset(self):
            self.snake.reset()
            self.food.randomize_position(self.snake.positions)
            self.game_over = False
            self.paused = False
        
        def run(self):
            while True:
                self.handle_events()
                self.update()
                self.draw(screen)
                clock.tick(10)  # 控制游戏速度
else:
    class Game:
        def __init__(self):
            self.snake = Snake()
            self.food = Food(self.snake)
            self.game_over = False
            self.paused = False
            
            # 创建计分板
            self.score_display = turtle.Turtle()
            self.score_display.speed(0)
            self.score_display.color("white")
            self.score_display.penup()
            self.score_display.hideturtle()
            self.score_display.goto(0, HEIGHT // 2 - 50)
            self.update_score()
            
            # 创建帮助信息
            self.help_display = turtle.Turtle()
            self.help_display.speed(0)
            self.help_display.color("white")
            self.help_display.penup()
            self.help_display.hideturtle()
            self.help_display.goto(0, -HEIGHT // 2 + 30)
            self.help_display.write("方向键控制移动 | P键暂停", align="center", font=("SimHei", 16, "normal"))
            
            # 设置按键监听
            wn.listen()
            wn.onkeypress(lambda: self.snake.turn(UP), "Up")
            wn.onkeypress(lambda: self.snake.turn(DOWN), "Down")
            wn.onkeypress(lambda: self.snake.turn(LEFT), "Left")
            wn.onkeypress(lambda: self.snake.turn(RIGHT), "Right")
            wn.onkeypress(self.toggle_pause, "p")
            wn.onkeypress(self.reset, "r")
            wn.onkeypress(self.quit_game, "q")
        
        def toggle_pause(self):
            if not self.game_over:
                self.paused = not self.paused
        
        def update_score(self):
            self.score_display.clear()
            self.score_display.write(f"分数: {self.snake.score}", align="center", font=("SimHei", 24, "normal"))
        
        def handle_events(self):
            # 在turtle中，事件通过onkeypress处理，这里不需要额外处理
            pass
        
        def update(self):
            if not self.game_over and not self.paused:
                # 移动蛇
                if not self.snake.move():
                    self.game_over = True
                    self.show_game_over()
                
                # 检查是否吃到食物
                if self.snake.get_head_position() == self.food.get_position():
                    self.snake.grow()
                    self.snake.score += 10
                    self.update_score()
                    self.food.randomize_position(self.snake)
        
        def draw(self):
            # 显示暂停状态
            if self.paused:
                pause_display = turtle.Turtle()
                pause_display.speed(0)
                pause_display.color("white")
                pause_display.penup()
                pause_display.hideturtle()
                pause_display.goto(0, 0)
                pause_display.write("暂停中 - 按P继续", align="center", font=("SimHei", 30, "normal"))
                wn.update()
                time.sleep(0.5)
                pause_display.clear()
            else:
                wn.update()
        
        def show_game_over(self):
            # 显示游戏结束信息
            game_over_display = turtle.Turtle()
            game_over_display.speed(0)
            game_over_display.color("red")
            game_over_display.penup()
            game_over_display.hideturtle()
            
            game_over_display.goto(0, 50)
            game_over_display.write("游戏结束!", align="center", font=("SimHei", 40, "normal"))
            
            game_over_display.goto(0, 0)
            game_over_display.color("white")
            game_over_display.write(f"最终分数: {self.snake.score}", align="center", font=("SimHei", 24, "normal"))
            
            game_over_display.goto(0, -50)
            game_over_display.write("按R重新开始，按Q退出", align="center", font=("SimHei", 20, "normal"))
        
        def reset(self):
            # 清除游戏结束信息
            for turtle_obj in turtle.turtles():
                if turtle_obj not in [self.snake.segments[0], self.food.turtle]:
                    turtle_obj.clear()
            
            # 重置游戏
            self.snake.reset()
            self.food.randomize_position(self.snake)
            self.update_score()
            self.game_over = False
            self.paused = False
        
        def quit_game(self):
            wn.bye()
            sys.exit()
        
        def run(self):
            try:
                while True:
                    self.handle_events()
                    self.update()
                    self.draw()
                    time.sleep(0.1)  # 控制游戏速度
            except turtle.Terminator:
                # 当窗口关闭时，turtle会抛出Terminator异常
                pass

# 启动游戏
if __name__ == "__main__":
    print(f"贪食蛇游戏启动中...")
    print(f"使用{'Pygame' if pygame_available else 'Turtle'}引擎")
    
    game = Game()
    game.run()