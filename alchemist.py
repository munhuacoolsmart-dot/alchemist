import turtle
import random

# --- 1. ENGINE SETUP ---
screen = turtle.Screen()
screen.setup(700, 700)
screen.bgcolor("#1b4332")
screen.title("THE ALCHEMIST'S MAZE")
screen.tracer(0)

# Game State
inventory = {"gold": 0, "keys": 0}
game_on = True

# --- 2. GRID SYSTEM ---
# W = Wall, P = Player, G = Gold, K = Key, E = Enemy, D = Door
MAZE_MAP = [
    "WWWWWWWWWWWWWWWWWW",
    "WP      W        W",
    "W  WW   W   WW   W",
    "W   W       W  G W",
    "W   WWWWWWWWW    W",
    "W        W       W",
    "WWWW     W   WWWWW",
    "W     K  W       W",
    "W   WWWWWWWWW    W",
    "W        W     E W",
    "W   G    W       W",
    "WWWWWWWWWWWWWDWWWW"
]

walls, items, enemies = [], [], []

class Sprite(turtle.Turtle):
    def __init__(self, shape, color, x, y):
        super().__init__(shape=shape)
        self.penup(); self.color(color)
        self.goto(x, y)

# --- 3. GENERATING THE WORLD ---
player = None
door = None

def build_maze():
    global player, door
    start_x, start_y = -280, 280
    for row in MAZE_MAP:
        for char in row:
            if char == "W":
                w = Sprite("square", "#081c15", start_x, start_y)
                walls.append(w)
            elif char == "P":
                player = Sprite("triangle", "#d8f3dc", start_x, start_y)
            elif char == "G":
                g = Sprite("circle", "#ffb703", start_x, start_y)
                g.type = "gold"; items.append(g)
            elif char == "K":
                k = Sprite("square", "#00b4d8", start_x, start_y)
                k.shapesize(0.5, 0.5); k.type = "key"; items.append(k)
            elif char == "E":
                e = Sprite("circle", "#ef233c", start_x, start_y)
                enemies.append(e)
            elif char == "D":
                door = Sprite("square", "#9b2226", start_x, start_y)
            start_x += 32
        start_y -= 32
        start_x = -280

build_maze()

# --- 4. MOVEMENT & COLLISION ---
def move(dx, dy):
    global game_on
    if not game_on: return
    
    new_x = player.xcor() + dx
    new_y = player.ycor() + dy
    
    # Check Wall Collision
    can_move = True
    for w in walls:
        if abs(new_x - w.xcor()) < 20 and abs(new_y - w.ycor()) < 20:
            can_move = False
    
    # Check Door Collision
    if abs(new_x - door.xcor()) < 20 and abs(new_y - door.ycor()) < 20:
        if inventory["keys"] > 0:
            print("ESCAPE SUCCESSFUL!")
            game_on = False
        else:
            can_move = False # Locked!

    if can_move:
        player.goto(new_x, new_y)

# --- 5. INTERACTION LOOP ---
screen.listen()
screen.onkeypress(lambda: move(0, 32), "Up")
screen.onkeypress(lambda: move(0, -32), "Down")
screen.onkeypress(lambda: move(-32, 0), "Left")
screen.onkeypress(lambda: move(32, 0), "Right")

ui = turtle.Turtle(); ui.hideturtle(); ui.penup(); ui.color("white"); ui.goto(-280, 310)

while game_on:
    # Item Pickup
    for i in items[:]:
        if player.distance(i) < 20:
            if i.type == "gold": inventory["gold"] += 10
            if i.type == "key": inventory["keys"] += 1
            i.hideturtle(); items.remove(i)

    # Enemy Patrol
    for e in enemies:
        if player.distance(e) < 20:
            game_on = False
            ui.goto(0,0); ui.write("CAUGHT BY THE SHADOW", align="center", font=("Courier", 24, "bold"))

    # UI Update
    ui.clear(); ui.goto(-280, 310)
    ui.write(f"GOLD: {inventory['gold']}  KEYS: {inventory['keys']}", font=("Courier", 16, "bold"))
    
    if not game_on and inventory["keys"] > 0:
        ui.goto(0,0); ui.write("MAZE ESCAPED!", align="center", font=("Courier", 32, "bold"))

    screen.update()

screen.exitonclick()