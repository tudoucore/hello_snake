import turtle
import time
import random

# 游戏窗口设置
wn = turtle.Screen()
wn.title("贪食蛇游戏")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)  # 关闭窗口自动刷新

# 游戏常量
DELAY = 0.1
SNAKE_SIZE = 20

# 创建蛇头
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("blue")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# 创建食物
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# 创建蛇的身体部分列表
segments = []

# 创建分数显示
score = 0
high_score = 0

pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("分数: 0  最高分: 0", align="center", font=("SimHei", 24, "normal"))

# 游戏状态
paused = False
game_over = False

# 函数定义
def go_up():
    if head.direction != "down" and not game_over:
        head.direction = "up"

def go_down():
    if head.direction != "up" and not game_over:
        head.direction = "down"

def go_left():
    if head.direction != "right" and not game_over:
        head.direction = "left"

def go_right():
    if head.direction != "left" and not game_over:
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + SNAKE_SIZE)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - SNAKE_SIZE)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - SNAKE_SIZE)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + SNAKE_SIZE)

def toggle_pause():
    global paused
    if not game_over:
        paused = not paused

def reset_game():
    global score, game_over
    score = 0
    game_over = False
    paused = False
    
    # 隐藏所有身体部分
    for segment in segments:
        segment.goto(1000, 1000)  # 移出屏幕
    segments.clear()
    
    # 重置蛇头位置和方向
    head.goto(0, 0)
    head.direction = "stop"
    
    # 随机放置食物
    random_food_position()
    
    # 更新分数显示
    pen.clear()
    pen.write(f"分数: {score}  最高分: {high_score}", align="center", font=("SimHei", 24, "normal"))
    
    # 清除游戏结束信息
    for t in wn.turtles():
        if t != head and t != food and t != pen:
            t.clear()
            t.hideturtle()

def random_food_position():
    # 确保食物不会出现在蛇身上
    while True:
        x = random.randint(-270, 270)
        y = random.randint(-270, 270)
        
        # 确保食物不会与蛇重叠
        collision = False
        # 检查是否与蛇头重叠
        if head.distance(x, y) < SNAKE_SIZE - 1:
            collision = True
        # 检查是否与身体部分重叠
        for segment in segments:
            if segment.distance(x, y) < SNAKE_SIZE - 1:
                collision = True
                break
        
        if not collision:
            food.goto(x, y)
            break

def show_game_over():
    # 显示游戏结束信息
    over_text = turtle.Turtle()
    over_text.speed(0)
    over_text.color("red")
    over_text.penup()
    over_text.hideturtle()
    over_text.goto(0, 0)
    over_text.write("游戏结束!", align="center", font=("SimHei", 40, "normal"))
    
    restart_text = turtle.Turtle()
    restart_text.speed(0)
    restart_text.color("white")
    restart_text.penup()
    restart_text.hideturtle()
    restart_text.goto(0, -50)
    restart_text.write("按R重新开始", align="center", font=("SimHei", 20, "normal"))

# 键盘绑定
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")
wn.onkeypress(toggle_pause, "p")
wn.onkeypress(reset_game, "r")

# 主游戏循环
while True:
    try:
        wn.update()
        
        if not paused and not game_over:
            # 检查是否与边界碰撞
            if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
                time.sleep(1)
                game_over = True
                show_game_over()
                continue
            
            # 检查是否吃到食物
            if head.distance(food) < SNAKE_SIZE - 1:
                # 随机放置食物
                random_food_position()
                
                # 添加新的身体部分
                new_segment = turtle.Turtle()
                new_segment.speed(0)
                new_segment.shape("square")
                new_segment.color("green")
                new_segment.penup()
                segments.append(new_segment)
                
                # 增加分数
                score += 10
                
                if score > high_score:
                    high_score = score
                
                # 更新分数显示
                pen.clear()
                pen.write(f"分数: {score}  最高分: {high_score}", align="center", font=("SimHei", 24, "normal"))
            
            # 移动身体部分
            for index in range(len(segments) - 1, 0, -1):
                x = segments[index - 1].xcor()
                y = segments[index - 1].ycor()
                segments[index].goto(x, y)
            
            # 移动第一个身体部分到蛇头的位置
            if len(segments) > 0:
                x = head.xcor()
                y = head.ycor()
                segments[0].goto(x, y)
            
            move()
            
            # 检查是否与自身碰撞
            for segment in segments:
                if segment.distance(head) < SNAKE_SIZE - 1:
                    time.sleep(1)
                    game_over = True
                    show_game_over()
                    break
        
        # 如果游戏暂停，显示暂停信息
        if paused and not game_over:
            pause_text = turtle.Turtle()
            pause_text.speed(0)
            pause_text.color("white")
            pause_text.penup()
            pause_text.hideturtle()
            pause_text.goto(0, 0)
            pause_text.write("暂停中 - 按P继续", align="center", font=("SimHei", 30, "normal"))
            wn.update()
            time.sleep(0.5)
            pause_text.clear()
        
        time.sleep(DELAY)
    except turtle.Terminator:
        # 当窗口关闭时，turtle会抛出Terminator异常
        break
    except Exception as e:
        print(f"发生错误: {e}")
        break