#intialisation
import pygame
import random
from pygame import mixer
from beyblade import Beyblade
mixer.init()
pygame.init()
screen_width=600
screen_height=480
clock=pygame.time.Clock()
screen=pygame.display.set_mode((screen_width, screen_height))
angle=120000
#main menu and variables setup:
font=pygame.font.SysFont("arialblack",40)
font_info=pygame.font.SysFont("arialblack",12)
font_infoHeading=pygame.font.SysFont("arialblack",20)
font_subheading=pygame.font.SysFont("arialblack",35)
background=pygame.image.load("peakpx.jpg").convert()
#control page:
font_controls=pygame.font.SysFont("arialblack",30)
contr=pygame.image.load("control.jpg").convert()
#end page:
spin_finish=pygame.image.load("spin finish bg.png")
#create dragoon beyblade:
beylist=['dragoon.png','dranzer.png','drigger.png','draciel.png']
beyblade=random.choice(beylist)
'dragoon.png'
#create dranzer beyblade:
Abeyblade=random.choice(beylist)
'dranzer.png'
#create drigger beyblade:
AIbeyblade='drigger.png'
#create draciel beyblade:
Ibeyblade='draciel.png'

#stadium and text assets:
stadium=pygame.image.load("stadium.png").convert_alpha()
stadium_rect=stadium.get_rect()
rect=pygame.Rect(140,80,330,330)
corner_rect1=pygame.Rect(90,30,80,60)
corner_rect2=pygame.Rect(440,390,80,60)
corner_rect3=pygame.Rect(430,30,80,60)
corner_rect4=pygame.Rect(90,390,80,60)
#colors:
white=(255,255,255)
red=(255,0,0)
orange=(255,100,0)
sky_blue=(0,150,255)
green=(0,255,100)
silver=(217,215,215)
blue=(0,0,200)
purple=(180,0,180)
pink=(255,100,200)
teal=(3,252,186)
pygame.mouse.set_visible(0)
pygame.display.set_caption('Beyblade: The Game')
#background music:
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.play(-1,0.0,5000)
#draw text function:
def draw_text(text,font,text_col,x,y):
    img=font.render(text, True, text_col)
    screen.blit(img,(x,y))
#RPM bar:
def draw_RPMbar(RPM,x,y,angle):
    ratio = RPM/120000
    pygame.draw.rect(screen,white,(x-2,y-2,304,34))
    pygame.draw.rect(screen,red,(x,y,300,30))
    pygame.draw.rect(screen,green,(x,y,ratio*300,30))
#triggers and boolean conditions:
info_page=False
control_page=False
game_start=False
game_over=False
#intialise beyblade
beyblade1=Beyblade(1,180,200,beyblade,angle)
beyblade2=Beyblade(2,340,200,Abeyblade,angle)
run=True
while run:
    clock.tick(60)
    screen.blit(background,(0,0))
    draw_text("Beyblade: The Game",font,white,100,0)
    if game_start == False:
        draw_text("Press SPACE to start",font,red,100,400)
    elif game_start == True:
        screen.blit(contr,(0,0))
        draw_text("CONTROLS:",font,purple,25,0)
        draw_text("player 1 controls:",font_subheading,orange,25,35)
        draw_text("1. W A S D, to move the beyblade.",font_controls,orange,25,75)
        draw_text("player 2 controls:",font_subheading,green,25,155)
        draw_text("1. I J K L, to move the beyblade.",font_controls,green,25,195)
        draw_text("Press O to know objective",font,silver,20,400)
    if control_page == True and game_over == False:
        screen.blit(contr,(0,0))
        draw_text("OBJECTIVE:",font,pink,25,0)
        draw_text("1.Take out the opponent beyblade",font_controls,blue,25,75)
        draw_text("out of the stadium by attacking it.",font_controls,blue,25,115)
        draw_text("2. Or survive by out-spin the",font_controls,sky_blue,25,195)
        draw_text("opponent beyblade.",font_controls,sky_blue,25,235)
        draw_text("Press P to play the game",font,teal,25,400)
    if info_page == True and control_page == True and game_over == False:
        angle-=40
        screen.fill((80,80,80))
        pygame.draw.rect(screen,(80,80,80),rect)
        pygame.draw.rect(screen,(80,80,80),corner_rect1)
        pygame.draw.rect(screen,(80,80,80),corner_rect2)
        pygame.draw.rect(screen,(80,80,80),corner_rect3)
        pygame.draw.rect(screen,(80,80,80),corner_rect4)
        screen.blit(stadium,(130,70))
        draw_RPMbar(beyblade1.RPM,20,20,angle)
        draw_RPMbar(beyblade2.RPM,250,430,angle)
        beyblade1.move(screen_width,screen_height,angle,beyblade2)
        beyblade1.draw(screen,angle)
        beyblade2.move(screen_width,screen_height,angle,beyblade1)
        beyblade2.draw(screen,angle)
        draw_text(beyblade[:-4],font_subheading,red,20,45)
        draw_text(Abeyblade[:-4],font_subheading,sky_blue,415,380)
    if beyblade1.rect.colliderect(rect)==False or beyblade1.rect.colliderect(corner_rect1)==True or beyblade1.rect.colliderect(corner_rect2)==True or beyblade1.rect.colliderect(corner_rect3)==True or beyblade1.rect.colliderect(corner_rect4)==True:
        game_over = True
        screen.blit(spin_finish,(0,0))
        draw_text("Stadium Out!!!",font,white,160,200)
        draw_text("Player 2 Wins",font,white,160,240)
    if beyblade2.rect.colliderect(rect)==False or beyblade2.rect.colliderect(corner_rect1)==True or beyblade2.rect.colliderect(corner_rect2)==True or beyblade2.rect.colliderect(corner_rect3)==True or beyblade2.rect.colliderect(corner_rect4)==True:
        game_over = True
        screen.blit(spin_finish,(0,0))
        draw_text("Stadium Out!!!",font,white,160,200)
        draw_text("Player 1 Wins",font,white,160,240)
    if beyblade2.RPM <= 0:
        game_over = True
        screen.blit(spin_finish,(0,0))
        draw_text("Spin Finish!!!",font,white,160,200)
        draw_text("Player 1 Wins",font,white,160,240)
    if beyblade1.RPM <= 0:
        game_over = True
        screen.blit(spin_finish,(0,0))
        draw_text("Spin Finish!!!",font,white,160,200)
        draw_text("Player 2 Wins",font,white,160,240)
    if beyblade2.RPM <=0 and beyblade1.RPM <= 0 and game_over == False:
        game_over = True
        screen.blit(spin_finish,(0,0))
        draw_text("Draw!!!",font,white,160,200)
        draw_text("By both the bey spinout at the same time",font,white,160,240)
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_start= True
            if event.key == pygame.K_p:
                info_page= True
            if event.key == pygame.K_o:
                control_page= True
        if event.type == pygame.QUIT:
            run= False
    pygame.display.update()
pygame.quit()
