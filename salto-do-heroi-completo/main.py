import pgzrun
import random

WIDTH = 800
HEIGHT = 400
GROUND_Y = 350
META_X = 760

game_state = "menu"
score = 0
time_left = 30
level = 1
lives = 3
game_timer = 0
best_score = 0
sound_on = True

class Hero:
    def __init__(self):
        self.actor = Actor("heroi_idle1", (100, GROUND_Y))
        self.vy, self.on_ground, self.speed, self.jump_power = 0, True, 5, 9
        self.invulnerable = 0
        self.frame = 0

    def update(self):
        self.frame += 0.15
        if self.invulnerable > 0: 
            self.invulnerable -= 1
        
        move = 0
        
        if keyboard.left and self.actor.x > 30: 
            move = -self.speed
            self.actor.x -= self.speed
        if keyboard.right and self.actor.x < WIDTH - 30: 
            move = self.speed
            self.actor.x += self.speed
        
        
        if keyboard.space and self.on_ground:
            self.vy = -self.jump_power
            self.on_ground = False
            if sound_on:
                try: sounds.pulo.play()
                except: pass
        
        self.vy += 0.45
        self.actor.y += self.vy
        if self.actor.y >= GROUND_Y:
            self.actor.y, self.vy, self.on_ground = GROUND_Y, 0, True
        
        if move != 0:
            self.actor.image = "heroi_andando1" if int(self.frame) % 2 else "heroi_andando2"
        else:
            self.actor.image = "heroi_idle1" if int(self.frame) % 2 else "heroi_idle2"

    def draw(self):
        if self.invulnerable % 10 < 5:
            self.actor.draw()
    
    @property
    def x(self):
        return self.actor.x
    
    @property 
    def y(self):
        return self.actor.y

class Enemy:
    def __init__(self, x):
        self.actor = Actor("inimigo1", (x, GROUND_Y))
        self.direction = random.choice([-1, 1])
        self.speed = 2
        self.frame = 0

    def update(self):
        self.frame += 0.15
        self.actor.x += self.direction * self.speed
        if self.actor.x < 20 or self.actor.x > WIDTH - 20: 
            self.direction *= -1
        
        self.actor.image = "inimigo1" if int(self.frame) % 2 else "inimigo2"

    def draw(self):
        self.actor.draw()
    
    @property
    def x(self):
        return self.actor.x
    
    @property 
    def y(self):
        return self.actor.y

class Coin:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.collected = False

    def draw(self):
        if not self.collected:
            screen.draw.filled_circle((self.x, self.y), 8, "yellow")
            screen.draw.text("$", center=(self.x, self.y), color="black", fontsize=12)
hero = Hero()
enemies = []
coins = []

buttons = [
    Rect(300, 150, 200, 40),  
    Rect(300, 210, 200, 40),  
    Rect(300, 270, 200, 40),  
]

def reset_game():
    global hero, enemies, coins, game_state, score, lives, time_left, level, game_timer
    hero = Hero()
    enemies = [Enemy(400 + i * 150) for i in range(3)]
    coins = [Coin(200 + i * 100, GROUND_Y - 30) for i in range(5)]
    score = 0
    lives = 3
    time_left = 45
    game_timer = 0
    game_state = "playing"
    if sound_on:
        try: music.play("musica")
        except: pass

def update():
    global game_state, score, time_left, game_timer, best_score, lives
    
    if game_state == "playing":
        game_timer += 1
        if game_timer % 60 == 0: 
            time_left -= 1
        
        hero.update()
        for e in enemies: 
            e.update()
        
        for e in enemies:
            if abs(hero.x - e.x) < 30 and abs(hero.y - e.y) < 30 and hero.invulnerable == 0:
                lives -= 1
                hero.invulnerable = 120
                if sound_on:
                    try: sounds.batida.play()
                    except: pass
                if lives <= 0: 
                    game_state = "dead"
        
        for c in coins:
            if not c.collected and abs(hero.x - c.x) < 25 and abs(hero.y - c.y) < 25:
                c.collected = True
                score += 10
        
        if hero.x >= META_X:
            score += time_left * 5
            game_state = "victory"
        elif time_left <= 0:
            game_state = "dead"
        
        if score > best_score: 
            best_score = score

def draw():
    screen.clear()
    
    if game_state == "menu":
        draw_menu()
    elif game_state == "playing":
        draw_game()
    elif game_state == "victory":
        draw_victory()
    elif game_state == "dead":
        draw_dead()

def draw_menu():
    screen.draw.text("SALTO DO HERÓI", center=(WIDTH//2, 80), fontsize=50, color="cyan")
    screen.draw.text(f"Melhor Pontuação: {best_score}", center=(WIDTH//2, 120), color="gold")
    
    labels = ["JOGAR", f"Som: {'ON' if sound_on else 'OFF'}", "SAIR"]
    colors = ["darkgreen", "darkblue", "darkred"]
    for i, btn in enumerate(buttons):
        screen.draw.filled_rect(btn, colors[i])
        screen.draw.textbox(labels[i], btn, color="white")

def draw_game():
    screen.draw.filled_rect(Rect(0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y), "darkgreen")
    
    screen.draw.text(f"Pontos: {score}", (10, 10), color="white", fontsize=24)
    screen.draw.text(f"Vidas: {lives}", (10, 35), color="red", fontsize=24)
    screen.draw.text(f"Tempo: {time_left}", (10, 60), color="yellow", fontsize=24)
    
    screen.draw.filled_rect(Rect(META_X-10, 0, 20, HEIGHT), "gold")
    screen.draw.text("META", center=(META_X, 50), color="black", fontsize=20)
    
    hero.draw()
    for e in enemies: 
        e.draw()
    for c in coins: 
        c.draw()

def draw_victory():
    screen.draw.text("VITÓRIA!", center=(WIDTH//2, HEIGHT//2-50), fontsize=50, color="gold")
    screen.draw.text(f"Pontuação: {score}", center=(WIDTH//2, HEIGHT//2), color="white")
    screen.draw.text("Clique para voltar ao menu", center=(WIDTH//2, HEIGHT//2+40), color="cyan")

def draw_dead():
    screen.draw.text("GAME OVER", center=(WIDTH//2, HEIGHT//2-50), fontsize=50, color="red")
    screen.draw.text(f"Pontuação Final: {score}", center=(WIDTH//2, HEIGHT//2), color="white")
    if score == best_score and score > 0:
        screen.draw.text("NOVO RECORDE!", center=(WIDTH//2, HEIGHT//2+20), color="gold")
    screen.draw.text("Clique para voltar ao menu", center=(WIDTH//2, HEIGHT//2+50), color="yellow")

def on_mouse_down(pos):
    global game_state, sound_on
    
    if game_state == "menu":
        if buttons[0].collidepoint(pos): 
            reset_game()
        elif buttons[1].collidepoint(pos):
            sound_on = not sound_on
            if not sound_on:
                try: music.stop()
                except: pass
        elif buttons[2].collidepoint(pos): 
            exit()
    elif game_state in ["victory", "dead"]:
        game_state = "menu"

def on_key_down(key):
    global game_state
    if key == keys.R and game_state == "dead": 
        reset_game()
    elif key == keys.ESCAPE: 
        game_state = "menu"

pgzrun.go()
