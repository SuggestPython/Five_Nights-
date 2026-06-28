import pygame
from random import randint
import time
FPS = 240
is_visible = False
is_visible2 = False
is_visible3 = False
is_visible4 = False
is_visible5 = False
dvercicle = False
running = False
running2 = False
running3 = False
running4 = False
running5 = False
energy1 = 700
timer = 0
scremer_timer = 0
randint1 = 0
randint2 = 0
randint3 = 0
monstr_1 = 0
night = 1
real_time = 0
real_timer = 0
real_timer2 = 0

pygame.init()

font = pygame.font.Font(None, 100)
font2 = pygame.font.Font(None, 200)
font3 = pygame.font.Font(None, 70)
text = font.render("Натисніть E щоб пропустити", True, (255, 255, 255))
text_1 = font.render("Ви лаборант, працюєте на ЗОНІ - 51,", True, (255, 255, 255))
text_2 = font.render("Монстри зламали в'язниці, і тепер", True, (255, 255, 255))
text_3 = font.render("Шукають вас, але ви сховалися", True, (255, 255, 255))
text_4 = font.render("в лаборантській, тепер вам треба вижити...", True, (255, 255, 255))
text_5 = font.render("(червона кнопка - on/off двері,", True, (128, 128, 128))
text_6 = font.render("кнопка знизу - on/off камера)", True, (128, 128, 128))
night_2 = font2.render(f"ВИ ВИЖИЛИ 5 НОЧЕЙ!", True, (255, 255, 255))

screen = pygame.display.set_mode((1600, 900))
kabinet = pygame.image.load("Nash_Kabinet.png")
kabinet = pygame.transform.scale(kabinet, (1600, 900))

menu_1 = pygame.image.load("Menu.png")
menu_1 = pygame.transform.scale(menu_1, (1600, 900))

scremer_1 = pygame.image.load("Scremer_1.png")
scremer_1 = pygame.transform.scale(scremer_1, (1600, 900))

cadr1 = pygame.image.load("Cadr_1.png")
cadr1 = pygame.transform.scale(cadr1, (1400, 800))

cadr2 = pygame.image.load("Koridor.png")
cadr2 = pygame.transform.scale(cadr2, (1400, 800))

cadr3 = pygame.image.load("Lab_1.png")
cadr3 = pygame.transform.scale(cadr3, (1400, 800))

cadr4 = pygame.image.load("Lab_2.png")
cadr4 = pygame.transform.scale(cadr4, (1400, 800))

cadr5 = pygame.image.load("Lab_3.png")
cadr5 = pygame.transform.scale(cadr5, (1400, 800))

dveri = pygame.image.load("Dver.png")
dveri = pygame.transform.scale(dveri, (1480, 800))

monster_1 = pygame.image.load("Monstr_1.png")
monster_1 = pygame.transform.scale(monster_1, (1200, 680))

monster_2 = pygame.image.load("Monstr_2.png")
monster_2 = pygame.transform.scale(monster_2, (300, 300))

monster_3 = pygame.image.load("Monstr_3.png")
monster_3 = pygame.transform.scale(monster_3, (300, 300))

new_game = pygame.image.load("New_game.png")
new_game = pygame.transform.scale(new_game, (400, 170))

exit_game = pygame.image.load("Exit_game.png")
exit_game = pygame.transform.scale(exit_game, (400, 170))

camera = pygame.image.load("Knopka_dveri.png")
camera = pygame.transform.scale(camera, (1200, 325))

pause = pygame.image.load("Pause.png")
pause = pygame.transform.scale(pause, (620, 300))

knopka_dveri = pygame.image.load("Camera.png")
knopka_dveri = pygame.transform.scale(knopka_dveri, (100, 100))

big_monster = pygame.image.load("Monstr_1.png")
big_monster = pygame.transform.scale(big_monster, (1480, 800))

big_monster2 = pygame.image.load("Monstr_2.png")
big_monster2 = pygame.transform.scale(big_monster2, (250, 300))
big_monster3 = pygame.image.load("Monstr_3.png")
big_monster3 = pygame.transform.scale(big_monster3, (250, 300))

class Button:
    def __init__(self, x, y):
        self.image = exit_game
        self.emagi = new_game
        self.caca = pause
        self.camera = camera
        self.knopka = knopka_dveri
        self.rect = pygame.Rect(x, y, 400, 170)
        self.rect1 = pygame.Rect(x, y, 1200, 325)
        self.rect2 = pygame.Rect(x, y, 100, 100)
    def draw(self, screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))
    def draw1(self, screen):
        screen.blit(self.emagi, (self.rect.x, self.rect.y))
    def draw2(self, screen):
        screen.blit(self.caca, (self.rect.x, self.rect.y))
    def draw3(self, screen):
        screen.blit(self.camera, (self.rect1.x, self.rect1.y))
    def draw4(self, screen):
        screen.blit(self.knopka, (self.rect2.x, self.rect2.y))

    def point(self):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                pygame.quit()
    def point2(self):
        global running, running2, running3
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                running = False
                running2 = False
                running3 = True
    def point3(self):
        global running, running2
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                running2 = True
                running = False
    def point4(self):
        global is_visible, is_visible2, is_visible3, is_visible4, is_visible5
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect1.collidepoint(event.pos):
                if is_visible or not is_visible:
                    is_visible = not is_visible
                if is_visible2:
                    is_visible2 = False
                    is_visible = False
                if is_visible3:
                    is_visible3 = False
                    is_visible = False
                if is_visible4:
                    is_visible4 = False
                    is_visible = False
                if is_visible5:
                    is_visible5 = False
                    is_visible = False
    def point5(self):
        global dvercicle
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect2.collidepoint(event.pos):
                dvercicle = not dvercicle
clock = pygame.time.Clock()

running2 = True

button = Button(900, 250)
button1 = Button(900, 50)
button2 = Button(1200, -20)
button3 = Button(200, 620)
button4 = Button(850, 450)

while True:
    while running5:
        screen.fill((0, 0, 0))
        screen.blit(night_2, (300, 500))
    while running3:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                if event.key == pygame.K_e:
                    running2 = False
                    running3 = False
                    running4 = True

        screen.fill((0, 0, 0))
        screen.blit(text, (300, 750))
        screen.blit(text_1, (200, 100))
        screen.blit(text_2, (210, 200))
        screen.blit(text_3, (250, 300))
        screen.blit(text_4, (70, 400))
        screen.blit(text_5, (250, 500))
        screen.blit(text_6, (280, 600))
        pygame.display.flip()
        clock.tick(FPS)

    while running4:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:
                    running4 = False
                    running = True
        night_1 = font2.render(f"Ніч {night}", True, (255, 255, 255))
        screen.fill((0, 0, 0))
        screen.blit(night_1, (630, 350))
        screen.blit(text, (300, 750))

        energy = 700
        real_timer = 0
        real_timer2 = 0
        real_time = 0

        randint2 = 0
        randint1 = 0

        pygame.display.flip()
        clock.tick(FPS)

    while running2:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()

            screen.blit(menu_1, (0, 0))
            button.draw(screen)
            button.point()
            button1.draw1(screen)
            button1.point2()

            if scremer_timer > 100:
                for i in range(1000):
                    screen.blit(scremer_1, (0, 0))
                scremer_timer = 0

        pygame.display.flip()
        clock.tick(FPS)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            false_timer = font3.render(f"{real_timer2}:{real_timer}", True, (0, 0, 0))
            energy = font3.render(f"Енергія: {energy1}", True, (0, 0, 0))

            screen.blit(kabinet, (0, 0))

            screen.blit(false_timer, (1100, 360))
            screen.blit(energy, (530, 100))



            button2.draw2(screen)
            button2.point3()

            timer += 1

            if timer > 25:
                randint1 = randint(1, 5)
                randint2 = randint(1, 5)
                randint3 = randint(1, 5)
                timer = 0


            button4.draw4(screen)
            button4.point5()

            if dvercicle:
                if energy1 > 0:
                    screen.blit(dveri, (-565, 135))
                    energy1 -= 1
                    button3.draw3(screen)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    is_visible = not is_visible

            if randint1 == 1:
                screen.blit(big_monster, (-500, 135))
                screen.blit(camera, (200, 620))
                if dvercicle:
                    screen.blit(dveri, (-565, 135))
                    button3.draw3(screen)
                    button3.point4()
                    scremer_timer = 0
                elif not dvercicle:
                    scremer_timer += 1
            if randint2 == 1:
                screen.blit(big_monster2, (110, 550))
                screen.blit(camera, (200, 620))
                if dvercicle:
                    screen.blit(dveri, (-565, 135))
                    button3.draw3(screen)
                    button3.point4()
                    scremer_timer = 0
                elif not dvercicle:
                    scremer_timer += 1
            if randint3 == 1:
                screen.blit(big_monster3, (110, 550))
                screen.blit(camera, (200, 620))
                if dvercicle:
                    screen.blit(dveri, (-565, 135))
                    button3.draw3(screen)
                    button3.point4()
                    scremer_timer = 0
                elif not dvercicle:
                    scremer_timer += 1

            button3.draw3(screen)
            button3.point4()

            if not is_visible:
                pass
            else:
                screen.blit(cadr1, (100, 60))
                button3.draw3(screen)
                if randint1 == 1:
                    screen.blit(monster_1, (500, 100))
                if randint2 == 1:
                    screen.blit(monster_2, (1000, 400))
                if randint3 == 1:
                    screen.blit(monster_3, (800, 400))
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w:
                        is_visible = False
                        is_visible2 = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible5 = False
                    if event.key == pygame.K_e:
                        is_visible2 = False
                        is_visible3 = True
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_r:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = True
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_t:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = True

            if not is_visible2:
                pass
            else:
                screen.blit(cadr2, (100, 60))
                button3.draw3(screen)
                if randint1 == 2:
                    screen.blit(monster_1, (500, 100))
                if randint2 == 2:
                    screen.blit(monster_2, (600, 400))
                if randint3 == 2:
                    screen.blit(monster_3, (800, 400))
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        is_visible2 = not is_visible2
                        is_visible = not is_visible
                    if event.key == pygame.K_q:
                        is_visible2 = False
                        is_visible = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible5 = False
                    if event.key == pygame.K_e:
                        is_visible2 = False
                        is_visible3 = True
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_r:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = True
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_t:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = True

            if not is_visible3:
                pass
            else:
                screen.blit(cadr3, (100, 60))
                button3.draw3(screen)
                if randint1 == 3:
                    screen.blit(monster_1, (500, 100))
                if randint2 == 3:
                    screen.blit(monster_2, (600, 400))
                if randint3 == 4:
                    screen.blit(monster_3, (800, 400))
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        is_visible3 = not is_visible3
                        is_visible = not is_visible
                    if event.key == pygame.K_q:
                        is_visible2 = False
                        is_visible = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible5 = False
                    if event.key == pygame.K_w:
                        is_visible2 = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_r:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = True
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_t:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = True

            if not is_visible4:
                pass
            else:
                screen.blit(cadr4, (100, 60))
                button3.draw3(screen)
                if randint1 == 4:
                    screen.blit(monster_1, (500, 100))
                if randint2 == 4:
                    screen.blit(monster_2, (600, 400))
                if randint3 == 4:
                    screen.blit(monster_3, (800, 400))
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        is_visible4 = not is_visible4
                        is_visible = not is_visible
                    if event.key == pygame.K_q:
                        is_visible2 = False
                        is_visible = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible5 = False
                    if event.key == pygame.K_w:
                        is_visible2 = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_e:
                        is_visible2 = False
                        is_visible3 = True
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_t:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = True
            if not is_visible5:
                pass
            else:
                screen.blit(cadr5, (100, 60))
                button3.draw3(screen)
                if randint1 == 5:
                    screen.blit(monster_1, (500, 100))
                if randint2 == 5:
                    screen.blit(monster_2, (700, 400))
                if randint3 == 5:
                    screen.blit(monster_3, (800, 400))
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        is_visible4 = not is_visible4
                        is_visible = not is_visible
                    if event.key == pygame.K_q:
                        is_visible2 = False
                        is_visible = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible5 = False
                    if event.key == pygame.K_w:
                        is_visible2 = True
                        is_visible3 = False
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_e:
                        is_visible2 = False
                        is_visible3 = True
                        is_visible4 = False
                        is_visible = False
                        is_visible5 = False
                    if event.key == pygame.K_r:
                        is_visible2 = False
                        is_visible3 = False
                        is_visible4 = True
                        is_visible = False
                        is_visible5 = False

            if scremer_timer > 100:
                running2 = True
                running = False


            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()

            real_time += 1

            if real_time > 200:
                real_timer += 1
            if real_timer > 59:
                real_timer2 += 1
                real_timer = 0

            if real_timer2 >= 7:
                running = False
                running4 = True
                night += 1

            if night > 5:
                running = False
                running5 = True

        pygame.display.flip()
        clock.tick(FPS)
