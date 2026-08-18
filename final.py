import pygame  # Description: Imports pygame module
import random  # Description: Imports random module
pygame.init()  # Description: INITializes pygame
pygame.font.init  # Description: INITializes fonts in pygame
pygame.key.set_repeat(1000)  # Description: Sets a delay for repeating a keyboard input when holding it down
game_font = pygame.font.SysFont(pygame.font.get_default_font(), 40)  # Description: Creates a new font called game_font. game_font takes the default font from the system fonts and is size 40.
shop_font = pygame.font.SysFont(pygame.font.get_default_font(), 20)  # Description: Creates a new font called shop_font. shop_font takes the default font from the system fonts and is size 20.
title_font = pygame.font.SysFont(pygame.font.get_default_font(), 200)  # Description: Creates a new font called title_font. title_font takes the default font from the system fonts and is size 200.
play_font = pygame.font.SysFont(pygame.font.get_default_font(), 100)  # Description: Creates a new font called play_font. play_font takes the default font from the system fonts and is size 100.
screen = pygame.display.set_mode((1280, 720))  # Description: Creates an empty screen that is 1280 to 720 pixels big.

ticks = 0  # Description: A new variable called ticks with the value of 0. Ticks represent the time, in terms of frames, in a game. Here, we use it to represent score.

# Contract: None --> None
# Description: reset_game() doesn't take in any parameters. reset_game() resets all the changed variables back to its original values to reset the game entirely.
#              This includes variables like coins, bullets, objects, surfaces, rectangle positions, booleans, lists, etc. Each variable that is created or changed
#              in this function acts as a global variable. reset_game() doesn't output anything.
# Unit tests:
# reset_game() --> None
# reset_game() --> None
# reset_game() --> None
def reset_game():
    global clock, running, dt, home_screen, tutorial_screen, end_screen, mass, vel, chasermass, chaservel, gravity, on_top, touch_obj, on_top2, touch_obj2, on_top3, touch_obj3, chaser_speed, goingleft, goingright, test, test2, chaser_surface, chaser_rect, obj_length, obj_sur, obj_rect, obj_sur2, obj_rect2, obj_sur3, obj_rect3, title_sur, title_rect, play_sur, play_rect, tutorial_sur, tutorial_rect, tutorial_text_sur,  tutorial_text_rect,  tutorial_info_lst, end_info_lst, end_info_fonts, coin_sur, coin_rect, coins, bullets, cooldown, shop_cooldown, coin_obstacle, shop_sur, shop_rect, shopitems, shopcosts, current_gun, bullets_sur, bullets_rect, pistol_sur, pistol_rect, revolver_sur, revolver_rect, shotgun_sur, shotgun_rect, rifle_sur, rifle_rect  # Description: Makes all the variables global.
    clock = pygame.time.Clock()  # Description: Creates an variable that tracks time
    running = True  # Description: The running boolean indicates whether or not the game is running.
    dt = 0  # Description: dt stands for delta time, or change in time. This is used to help make the gameplay movements smoother and more accurate despite lags.

    home_screen = True  # Description: The home_screen boolean dictates whether or not to load the home screen.
    tutorial_screen = False  # Description: The tutorial_screen boolean dictates whether or not to load the tutorial screen.
    end_screen = False  # Description: The end_screen boolean dictates whether or not to load the end screen.
    mass = 0  # Description: Variable that assists with the kinetics formula, which is used for gravity and jumping mechanics. This variable is for the player mass.
    vel = 0  # Description: Another variable that assists with the kinetics formula, which is used for gravity and jumping mechanics. This variable is for the player velocity.
    chasermass = 0  # Description: Variable that assists with the kinetics formula, which is used for gravity and jumping mechanics. This variable is specially reserved for the chaser.
    chaservel = 0  # Description: Another variable that assists with the kinetics formula, which is used for gravity and jumping mechanics. This variable is specially reserved for the chaser.
    gravity = True  # Description: The gravity boolean dictates whether or not to apply gravity in the game.
    on_top = False  # Description: The on_top boolean indicates if the player is on top of the bottom obstacle
    touch_obj = False  # Description: The touch_obj boolean indicates if the player is colliding with the bottom obstacle.
    on_top2 = False  # Description: The on_top2 boolean indicates if the player is on top of the middle obstacle
    touch_obj2 = False  # Description: The touch_obj2 boolean indicates if the player is colliding with the middle obstacle.
    on_top3 = False  # Description: The on_top3 boolean indicates if the player is on top of the top obstacle
    touch_obj3 = False  # Description: The touch_obj3 boolean indicates if the player is colliding with the top obstacle.
    chaser_speed = -1  # Description: This variable dictates the speed of the chaser, which is set to -1 initially. The chaser_speed is the number of pixels to the right the chaser moves per frame.
    goingleft = False  # Description: The going_left boolean indicates if the player is currently going left. So, when the player is clicking the left arrow or "a". Used to fix a bug.
    goingright = False  # Description: The going_right boolean indicates if the player is currently going right. So, when the player is clicking the right arrow or "d". Used to fix a bug.
    coin_obstacle = None  # Description: An empty variable that will be manipulated later on to dictate whether or not a coin spawns.

    # All object creation here is either:
    # Create the surface for the object by loading and converting the image into an optimized format, get the rectangle that the surface takes up, and set the surface position by manipulating the position of the rectangle.
    # OR, Create a pygame rectangle shaped surface, gets its rectangle, and change its position by doing the same steps as the one before.
    
    # Create the player surface, rectangle, and set its bottomleft position to 1000 pixels from the left, and 600 pixels from the top.
    test = pygame.image.load("test.png").convert_alpha()
    test2 = test.get_rect()
    test2.bottomleft = (1000, 600)
        
    # Create the chaser surface, rectangle, and set its bottomleft position to 0 pixels from the left, and 625 pixels from the top.
    chaser_surface = pygame.image.load("chaser.png").convert_alpha()
    chaser_surface = pygame.transform.scale_by(chaser_surface, 0.5)
    chaser_rect = chaser_surface.get_rect()
    chaser_rect.bottomleft = (0, 625)

    # Create the initial bottom obstacle surface, rectangle, and set its bottomleft position to 1280 pixels from the left, and 600 pixels from the top. The length of the bottom obstacle is randomized between 100 and 1000 with the random module.
    obj_length = random.randrange(100, 1000)
    obj_sur = pygame.Surface((obj_length, 100))
    obj_rect = obj_sur.get_rect()
    obj_rect.bottomleft = (1280, 600)

    # Create a placeholder surface and rectangle for the middle obstacle. This obstacle doesn't appear for the first obstacle.
    obj_sur2 = pygame.Surface((10, 10))
    obj_rect2 = obj_sur2.get_rect()
    obj_rect2.bottom = 1500
    
    # Create a placeholder surface and rectangle for the top obstacle. This obstacle doesn't appear for the first obstacle.
    obj_sur3 = pygame.Surface((10, 10))
    obj_rect3 = obj_sur3.get_rect()
    obj_rect3.bottom = 1500
    
    # Create a surface and rectangle for the coin. Scale the size of the coin by 10% to fit the game needs. Since there is no coin initially, set the coin position outside of the screen.
    coin_sur = pygame.image.load("coin.png").convert_alpha()
    coin_sur = pygame.transform.scale_by(coin_sur, 0.1)
    coin_rect = coin_sur.get_rect()
    coin_rect.bottom = -1000
    
    coins = 1  # Description: Set the initial coin count.
    bullets = 0  # Description: Set the initial bullet count.

    # Create a surface and rectangle for the shop. Make it gray, and place its center 640 pixels from the left, and 100 pixels from the top.
    shop_sur = pygame.Surface((800, 125))
    shop_sur.fill("gray")
    shop_rect = shop_sur.get_rect()
    shop_rect.center = (640, 100)
    
    shopitems = ["Magazine (1)","Pistol (2)", "Revolver (3)", "Shotgun (4)", "Assault Rifle (5)"]  # Description: The shopitems list is a list of the shop items. This list is looped later on to display it inside the shop.
    shopcosts = ["1 coin", "Owned", "5 coins", "12 coins", "24 coins"]  # Description: The shopcosts list is a list of the shop costs. This list is looped later on to display it inside the shop too.
    
    # Create a surface and rectangle for the bullets. Scale it into a size that fits in the shop and set its position into the shop.
    bullets_sur = pygame.image.load("bullets.png").convert_alpha()
    bullets_sur = pygame.transform.scale_by(bullets_sur, 0.15)
    bullets_rect = bullets_sur.get_rect()
    bullets_rect.bottomleft = (250, 100)
    # Create a surface and rectangle for the pistol. Scale it into a size that fits in the shop and set its position into the shop.
    pistol_sur = pygame.image.load("pistol.png").convert_alpha()
    pistol_sur = pygame.transform.scale_by(pistol_sur, 0.2)
    pistol_rect = pistol_sur.get_rect()
    pistol_rect.bottomleft = (400, 110)
    # Create a surface and rectangle for the revolver. Scale it into a size that fits in the shop and set its position into the shop.
    revolver_sur = pygame.image.load("revolver.png").convert_alpha()
    revolver_sur = pygame.transform.scale_by(revolver_sur, 0.175)
    revolver_rect = revolver_sur.get_rect()
    revolver_rect.bottomleft = (550, 110)
    # Create a surface and rectangle for the shotgun. Scale it into a size that fits in the shop and set its position into the shop.
    shotgun_sur = pygame.image.load("shotgun.png").convert_alpha()
    shotgun_sur = pygame.transform.scale_by(shotgun_sur, 0.135)
    shotgun_rect = shotgun_sur.get_rect()
    shotgun_rect.bottomleft = (700, 90)
    # Create a surface and rectangle for the assault rifle. Scale it into a size that fits in the shop and set its position into the shop.
    rifle_sur = pygame.image.load("rifle.png").convert_alpha()
    rifle_sur = pygame.transform.scale_by(rifle_sur, 0.25)
    rifle_rect = rifle_sur.get_rect()
    rifle_rect.bottomleft = (850, 125)
    
    current_gun = "pistol"  # Description: Set the initial gun the player owns to pistol, the default gun.
    cooldown = 0  # Description: Start a cooldown timer that increases by one every frame. This cooldown is for shooting.
    shop_cooldown = 0  # Description: Start a cooldown timer that increases by one every frame. This cooldown is for buying items.
    
    # Create the surface and rectangle for the title. Render the title with title_font, make it display "Triple T Runner", make its edges rounded, and set the rbg color. Then, set its position to 640 pixels from the left, and 200 pixels from the top.
    title_sur = title_font.render("Triple T Runner", True, (0, 0, 0))
    title_rect = title_sur.get_rect()
    title_rect.center = (640, 200)
    # Create the surface and rectangle for the play instructions. Render the title with play_font, make it display "Press Enter to play!", make its edges rounded, and set the rbg color. Then, set its position to 640 pixels from the left, and 350 pixels from the top.
    play_sur = play_font.render("Press Enter to play!", True, (0, 0, 0))
    play_rect = play_sur.get_rect()
    play_rect.center = (640, 350)
    # Create the surface and rectangle for the tutorial button. Fill it with the color white, and set its position to 640 pixels from the left, and 500 pixels from the top.
    tutorial_sur = pygame.Surface((300, 100))
    tutorial_rect = tutorial_sur.get_rect()
    tutorial_rect.center = (640, 500)
    tutorial_sur.fill("white")
    # Create the surface and rectangle for the tutorial button text. Render the title with game_font, make it display "Tutorial", make its edges rounded, and set the rbg color. Then, set its position to 640 pixels from the left, and 500 pixels from the top.
    tutorial_text_sur = game_font.render("Tutorial", True, (0, 0, 0))
    tutorial_text_rect = tutorial_text_sur.get_rect()
    tutorial_text_rect.center = (640, 500)
    # Description: tutorial_info_lst is a list that contains all the text for the tutorial page. Each item in this list is a separate line. This list is looped through later on to render.
    tutorial_info_lst = ["The main objective of this game is to avoid the Tung Tung Tung Sahur.", "Over time, the Tung Tung Tung Sahur will accelerate in speed.", "If you collide with him you lose.", "You are supposed to run away from Tung.", "Along the way, you have to both avoid obstacles and collect coins.", "You can use the coins to buy items to stun the Tung for a while.", "The Tung accelerates faster when out of screen, use bullets wisely", "The objective is to survive as long as possible.", "Press Space to exit or press Enter to play!"]
    # Description: end_info_lst is a list that contains all the text for the end page. Each item in this list is a separate line. This list is looped through later on to render.
    end_info_lst = ["Game Over", "You got caught by Tung Tung Tung Sahur!", "Press Enter to play again."]
    # Description: end_info_fonts is a list that contains all the different fonts for the end page. Each item in this list is a font for a separate line. This list is looped through later on to help render.
    end_info_fonts = [title_font, game_font, game_font]
reset_game()  # Description: calls reset_game() function to initally reset the game into a playable state.

# Contract: Rect + Integer + Integer --> Integer + Integer
# Description: apply_gravity applies gravity to a specific rectangle for one frame. This function takes in the rectangle that needs gravity applied to, the velocity of the object, and the mass of the object.
#              It updates the location of a rectangle based on its mass and velocity with a kenetics formula. If velocity goes below zero, the mass turns negative, and the rectangle begins falling. If the
#              rectangle reaches the floor, which we dictated to be 600 pixels from the top, the rectangle stops moving by setting the velocity and mass to zero. This function returns the updated velocity and
#              mass of the rectangle.
# Unit tests:
# apply_gravity(test2, 5, 5) --> vel = 4, mass = 5
# apply_gravity(obj_rect2, 5, 5) --> vel = 0, mass = 0
# apply_gravity(chaser_rect, 0, 7) --> vel = -1, mass = -5
def apply_gravity(rect, vel, mass):
    force = 0.35 * mass * (vel ** 2)
    rect.bottom -= force
    vel -= 1
    if vel < 0:
        mass = -5
    if rect.bottom > 600:
        rect.bottom = 600
        vel = 0
        mass = 0
    return vel, mass

# This program below creates a dictionary called shopitems_dict that contains shopitems indexes as keys, and the surface of the shopitems respective text. It also has placeholder keys, which contain the rectangle
# for the respective shopitems text. Each created object is 150 pixels away from each other.
shopitems_dict = {}
for itemindex in range(len(shopitems)):
    shopitems_dict[itemindex] = shop_font.render(shopitems[itemindex], True, (0, 0, 0))
    shopitems_dict[itemindex + 100] = shopitems_dict[itemindex].get_rect()
    shopitems_dict[itemindex + 100].topleft = (275 + itemindex * 150, 110)
    
# This font surface is created to display "Press E to shoot!", with rounded edges and a white color. 
shoot_surface = shop_font.render("Press E to shoot!", True, (255, 255, 255))

while running:  # Description: The entire game is kept within one while loop. The while loops runs when the boolean "running" is true. The game progresses by one frame each time the while loop runs.
    for event in pygame.event.get():  # Description: Loops through all the events occuring.
        if event.type == pygame.QUIT:  # Description: Checks if the event is the player pressing X on the top right.
            running = False  # Description: If the player pressed X, running is set to false, and the while loop ends, ending the program.
    if home_screen and not end_screen:  # Description: Check if we should display the homescreen. Also make sure that end screen is not being loaded.
        screen.fill(pygame.Color(86, 140, 240))  # Description: Fill the screen with a custom rbg light blue color.
        keys = pygame.key.get_pressed()  # Description: Get the state of all the keyboard buttons.
        if keys[pygame.K_RETURN]:  # Description: If the player pressed the enter/return key, start the game by setting the home_screen boolean to false.
            home_screen = False
        screen.blit(title_sur, title_rect)  # Description: Load the title.
        screen.blit(play_sur, play_rect)  # Description: Load the play instructions.
        screen.blit(tutorial_sur, tutorial_rect)  # Description: Load the tutorial button.
        screen.blit(tutorial_text_sur, tutorial_text_rect)  # Description: Load the tutorial button's text.
        if (pygame.mouse.get_pressed(num_buttons = 3)[0] == True) and (tutorial_rect.collidepoint(pygame.mouse.get_pos())):  # Description: Check if the player pressed their left mouse button on top of the tutorial button.
            tutorial_screen = True  # Description: Open the tutorial screen by setting tutorial_screen boolean to true.
    if tutorial_screen:  # Description: Check if the tutorial screen boolean is true. If true, render the tutorial screen.
        screen.fill(pygame.Color(86, 140, 240))  # Description: Fill the screen with a custom rbg light blue color.
        for index in range(len(tutorial_info_lst)): # This for loop creates a dictionary that uses the index of each line in tutorial_info_lst as keys for the font surface of each line, and the index of each line in tutorial_info_lst + 100 as placeholder keys for the rectangle. Each line of text is set to be vertically 50 pixels apart, and each line is then loaded.
            tutorial_dict = {}
            tutorial_dict[index] = game_font.render(tutorial_info_lst[index], True, (0, 0, 0))
            tutorial_dict[index + 100] = tutorial_dict[index].get_rect()
            tutorial_dict[index + 100].center = (640, 100 + index * 50)
            screen.blit(tutorial_dict[index], tutorial_dict[index + 100])
        if keys[pygame.K_SPACE]:  # Description: Check if the player pressed the space bar. If yes, exit the tutorial screen by setting the tutorial_screen boolean to false.
            tutorial_screen = False
    if end_screen:  # Description: Check if the end_screen boolean is true and should be loaded.
        screen.fill(pygame.Color(86, 140, 240))  # Description: Fill the screen with a custom rbg light blue color.
        for index in range(len(end_info_lst)): # This for loop creates a dictionary that uses the index of each line in end_info_lst as keys for the font surface of each line, and the index of each line in tutorial_info_lst + 100 as placeholder keys for the rectangle. Each line of text is set to be vertically 100 pixels apart, and each line is then loaded. This program also takes the end_info_fonts list and loops through it to make each line in the end screen different.
            end_dict = {}
            end_dict[index] = end_info_fonts[index].render(end_info_lst[index], True, (0, 0, 0))
            end_dict[index + 100] = end_dict[index].get_rect()
            end_dict[index + 100].center = (640, 250 + index * 100)
            screen.blit(end_dict[index], end_dict[index + 100])
        end_game_score_sur = game_font.render(f"Your score was: {ticks}", True, (0, 0, 0))  # Description: Create the surface and rectangle of a text that displays your final score using a format string. Set the position and load it.
        end_game_score_rect = end_game_score_sur.get_rect()
        end_game_score_rect.center = (640, 550)
        screen.blit(end_game_score_sur, end_game_score_rect)
        keys = pygame.key.get_pressed()  # Description: Get the state of all the keyboard buttons.
        if keys[pygame.K_RETURN]:  # Description: Check if the player pressed enter/return. If true, close the end screen by setting the end_screen boolean to false, and setting the home_screen boolean to true. Additionally, the ticks, which represents score, should be reset to zero for the replay.
            end_screen = False
            home_screen = True
            ticks = 0
        


    # Most of the game functionality is within this if loop, which will run if the game is not on the home screen.
    if not home_screen:
        goingleft = False
        goingright = False
        
        # First we load all the surfaces we had previously defined in reset_game(), and we blit them to the screen.
        pygame.image.load("background.jpg")
        
        bg = pygame.image.load("background.jpg")
        screen.blit(bg, (0, 0))
        
        screen.blit(test, test2)
        screen.blit(chaser_surface, chaser_rect)
        screen.blit(shop_sur, shop_rect)
        screen.blit(bullets_sur, bullets_rect)
        screen.blit(pistol_sur, pistol_rect)
        screen.blit(revolver_sur, revolver_rect)
        screen.blit(shotgun_sur, shotgun_rect)
        screen.blit(rifle_sur, rifle_rect)
        
        # Here, we create all the text and blit it to the screen.
        scorecountfont = pygame.font.SysFont("Arial", 40 )
        scorecount_surface = scorecountfont.render(str(ticks), True, (255, 255, 255))
        screen.blit(scorecount_surface, (1100, 50))
        
        coin_surface = scorecountfont.render(f"Coins: {coins}", True, (255, 255, 255))
        screen.blit(coin_surface, (20, 50))
        bullet_surface = scorecountfont.render(f"Bullets: {bullets}", True, (255, 255, 255))
        screen.blit(bullet_surface, (20, 100))
        
        screen.blit(shoot_surface, (20, 140))
        
        # This section takes the costs of the various items in the shop and displays them all on the screen under their respective item.
        shopcosts_dict = {}
        for costindex in range(len(shopcosts)):
            shopcosts_dict[costindex] = shop_font.render(shopcosts[costindex], True, (0, 0, 0))
            shopcosts_dict[costindex + 100] = shopcosts_dict[costindex].get_rect()
            shopcosts_dict[costindex + 100].topleft = (275 + costindex * 150, 135)

        for itemind in range(len(shopitems)):
            screen.blit(shopitems_dict[itemind], shopitems_dict[itemind + 100])
        for costind in range(len(shopcosts)):
            screen.blit(shopcosts_dict[costind], shopcosts_dict[costind + 100])

        # Here, the keybinds are established, and basic left and right motion are defined. When the respective buttons are clicked, the player will move 400 times the change in time. 
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            test2.left -= 400 * dt
            goingleft = True
            
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            test2.left += 400 * dt
            goingright = True
        
        # Jumping mechanics are first added here to set initial velocities and mass, while accounting for collisions with objects or the ground.
        if (keys[pygame.K_w] or keys[pygame.K_UP] or keys[pygame.K_SPACE]) and (test2.bottom == 600 or on_top or on_top2 or on_top3):
            vel = 6
            mass = 5
            on_top = False
            on_top2 = False
            on_top3 = False
        
        # Collisions between objects and the chaser are established so the chaser's velocity and mass change when collision occurs.
        for obstacle in [obj_rect, obj_rect2, obj_rect3]:
            if (obstacle.left < chaser_rect.right < obstacle.left + 20 and chaservel == 0):
                chaservel = 6
                chasermass = 5
        
        # Gravity is applied to both the chaser and the player.
        if gravity:
            vel, mass = apply_gravity(test2, vel, mass)
            chaservel, chasermass = apply_gravity(chaser_rect, chaservel, chasermass)
        
        # When chaser collides with obstacle, chaser will move to the top of the obstacle.
        for obstacle in [obj_rect, obj_rect2, obj_rect3]:
            if (chaser_rect.right > obstacle.left and chaser_rect.left < obstacle.right):
                chaser_rect.bottom = obstacle.top
                chaservel = 0
                chasermass = 0
        
        # Player cannot leave the boundaries of the screen.
        if test2.left <= 0:
            test2.left = 0
        if test2.right >= 1280:
            test2.right = 1280

        # Creates new obstacles when obstacle moves to the left of the screen. Creates a random amount of obstacles stacked on top of an obstacle with varying length.
        if obj_rect.right <= 0:
            obj_length = random.randrange(100, 1000)
            valid_obstacles = [] # The object that a coin can potentially be on.
            if obj_length > 100:
                obj_sur = pygame.Surface((obj_length, 100))
                obj_rect = obj_sur.get_rect()
                obj_rect.center = (1780, 550)
                valid_obstacles.append(obj_rect)
                obj_length -= random.randrange(100, obj_length)
            if obj_length > 100:
                obj_sur2 = pygame.Surface((obj_length, 100))
                obj_rect2 = obj_sur2.get_rect()
                obj_rect2.center = (1780, 450)
                valid_obstacles.remove(obj_rect)
                valid_obstacles.append(obj_rect2)
                obj_length -= random.randrange(100, obj_length)
            if obj_length > 100:
                obj_sur3 = pygame.Surface((obj_length, 100))
                obj_rect3 = obj_sur3.get_rect()
                obj_rect3.center = (1780, 350)
                valid_obstacles.remove(obj_rect2)
                valid_obstacles.append(obj_rect3)
            # Spawns coins on obstacles with 50% of a coin spawning on an obstacle.
            if random.random() < 0.5:
                coin_obstacle = valid_obstacles[0]
            else:
                coin_obstacle = None
        # Draws obstacles and coins to the screen.
        screen.blit(obj_sur, obj_rect)
        screen.blit(obj_sur2, obj_rect2)
        screen.blit(obj_sur3, obj_rect3)
        obj_rect.left -= 7
        obj_rect2.left -= 7
        obj_rect3.left -= 7
        screen.blit(coin_sur, coin_rect)
        if coin_obstacle is not None:
            coin_rect.centerx = coin_obstacle.centerx
            coin_rect.bottom = coin_obstacle.top
            screen.blit(coin_sur, coin_rect)
        # Establishes collisions with coins. If collision occurs, coin count increases by one and new coin is ready to spawn.
        if coin_obstacle is not None and test2.colliderect(coin_rect):
            coins += 1
            coin_obstacle = None
            coin_rect.bottom = -1000

    #-----------------------------------------------------------
        # A variable determines whether the player is touching an obstacle at a given moment.
        if pygame.Rect.colliderect(test2, obj_rect):
            touch_obj = True
        if not pygame.Rect.colliderect(test2, obj_rect):
            touch_obj = False
        # A variable determines whether the player is on top of an obstacle. It is defined as on top of an obstacle if it is both higher than but also touching the object.
        if (obj_rect.top - 20 < test2.bottom < obj_rect.top + 20) and (test2.right > obj_rect.left and test2.left < obj_rect.right):
            on_top = True
        if not (test2.right > obj_rect.left and test2.left < obj_rect.right):
            on_top = False 
            touch_obj = False
        # If the player is on top of an obstacle or is touching it from in front, the player will be pushed back by the obstacle.
        if (touch_obj and not on_top and not (touch_obj2 or touch_obj3)) or (not touch_obj and on_top and not (touch_obj2 or touch_obj3)):
            test2.left -= 7
        # Establishes collisions between the player and the obstacles. 
        if test2.colliderect(obj_rect):
            if goingright:
                test2.right = obj_rect.left
            if goingleft:
                test2.left = obj_rect.right
        # Will not fall through obstacle. Gravity disabled when player is on top of obstacle.
        if on_top:
            test2.bottom = obj_rect.top
            mass = 0
            vel = 0
    #-----------------------------------------------------------
        # Establishes collisions between player and obstacle 2. Mostly a repeat of previous code with player and obstacle interactions.
        if pygame.Rect.colliderect(test2, obj_rect2):
            touch_obj2 = True
        if not pygame.Rect.colliderect(test2, obj_rect2):
            touch_obj2 = False
        if (obj_rect2.top - 20 < test2.bottom < obj_rect2.top + 20) and (test2.right > obj_rect2.left and test2.left < obj_rect2.right):
            on_top2 = True
        if not (test2.right > obj_rect2.left and test2.left < obj_rect2.right):
            on_top2 = False 
            touch_obj2 = False
        if on_top2:
            test2.bottom = obj_rect2.top
            mass = 0
            vel = 0
        if touch_obj2 and not on_top2 and not touch_obj3:
            test2.left -= 7
        if not touch_obj2 and on_top2 and not touch_obj3:
            test2.left -= 7
        if test2.colliderect(obj_rect2) and goingright:
            test2.right = obj_rect2.left
        if test2.colliderect(obj_rect2) and goingleft:
            test2.left = obj_rect2.right
    #-----------------------------------------------------------
        # Establishes collisions between player and obstacle 3. Mostly a repeat of previous code with player and obstacle 2 interactions.
        if pygame.Rect.colliderect(test2, obj_rect3):
            touch_obj3 = True
        if not pygame.Rect.colliderect(test2, obj_rect3):
            touch_obj3 = False
        if (obj_rect3.top - 20 < test2.bottom < obj_rect3.top + 20) and (test2.right > obj_rect3.left and test2.left < obj_rect3.right):
            on_top3 = True
        if not (test2.right > obj_rect3.left and test2.left < obj_rect3.right):
            on_top3 = False 
            touch_obj3 = False
        if on_top3:
            test2.bottom = obj_rect3.top
            mass = 0
            vel = 0
        if touch_obj3 and not on_top3:
            test2.left -= 7
        if not touch_obj3 and on_top3:
            test2.left -= 7
        if test2.colliderect(obj_rect3) and goingright:
            test2.right = obj_rect3.left
        if test2.colliderect(obj_rect3) and goingleft:
            test2.left = obj_rect3.right
        
        # If chaser leaves screen, chaser will accelerate faster, increasing 0.02 per tick. If not, chaser will accelerate 0.005 per tick.
        if chaser_rect.right <= 0:
            chaser_speed += 0.020
        else:
            chaser_speed += 0.005
        chaser_rect.left += chaser_speed
        
        # Shooting mechanism established. Depending on the gun, clicking E will stun and push back the chaser different amounts. This only will happen given the player has bullets and whether a cooldown period has ended.
        if keys[pygame.K_e] and cooldown >= 15 and bullets >= 1:
            bullets -= 1
            cooldown = 0
            pygame.draw.line(screen, "yellow", test2.midleft, chaser_rect.midright)
            if current_gun == "pistol":
                chaser_speed -= 1
            if current_gun == "revolver":
                chaser_speed -= 1.5
                chaser_rect.left -= 10
            if current_gun == "shotgun":
                chaser_speed -= 2
                chaser_rect.left -= 25
            if current_gun == "rifle":
                chaser_speed -= 3
                chaser_rect.left -= 50
        
        # Keybinds established for buying guns or bullets. Coins are spent different amounts depending on what is being bought.
        if (coins >= 1) and (shop_cooldown >= 20) and (keys[pygame.K_1] or ((pygame.mouse.get_pressed(num_buttons = 3)[0] == True) and (bullets_rect.collidepoint(pygame.mouse.get_pos())))):
            bullets += 6
            coins -= 1
            shop_cooldown = 0
        if (coins >= 5) and (shop_cooldown >= 20) and (keys[pygame.K_3] or ((pygame.mouse.get_pressed(num_buttons = 3)[0] == True) and (revolver_rect.collidepoint(pygame.mouse.get_pos())))):
            coins -= 5
            current_gun = "revolver"
            shopcosts[2] = "Owned"
            shop_cooldown = 0
        if (coins >= 12) and (shop_cooldown >= 20) and (keys[pygame.K_4] or ((pygame.mouse.get_pressed(num_buttons = 3)[0] == True) and (shotgun_rect.collidepoint(pygame.mouse.get_pos())))):
            coins -= 12
            current_gun = "shotgun"
            shopcosts[3] = "Owned"
            shop_cooldown = 0
        if (coins >= 24) and (shop_cooldown >= 20) and (keys[pygame.K_5] or ((pygame.mouse.get_pressed(num_buttons = 3)[0] == True) and (rifle_rect.collidepoint(pygame.mouse.get_pos())))):
            coins -= 24
            current_gun = "rifle"
            shopcosts[4] = "Owned"
            shop_cooldown = 0
        
        # If player collides with chaser, game ends, all variables are reset, and end screen is displayed.
        if pygame.Rect.colliderect(test2, chaser_rect):
            reset_game()
            end_screen = True
        
        # Cooldown period and shop cooldown increases by 1 every tick. Ticks are increased by 1 every tick until game ends. Cooldown period is reset when gun is fired; shop cooldown is reset when item is bought.
        shop_cooldown += 1
        cooldown += 1
        ticks += 1
    
    # Updates the screen every tick.
    pygame.display.flip()
    # Updates the change in time.
    dt = clock.tick(60) / 1000

# Closes pygame.
pygame.quit()







