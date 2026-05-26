import pygame
import random

screen_width=500
screen_height=400
mvspeed=5
fontsize=72

pygame.init()
bg=pygame.transform.scale(pygame.image.load('bg.jpg'), (screen_width, screen_height))
font=pygame.font.SysFont('Arial', fontsize)

class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()

        self.image=pygame.Surface([width, height])
        self.image.fill((pygame.Color('white')))
        pygame.draw.rect(self.image, color, [0, 0, width, height])  
        self.rect=self.image.get_rect()

    def move(self, xchange, ychange):
        self.rect.x = max(min(self.rect.x + xchange, screen_width - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + ychange, screen_height - self.rect.height), 0)

screen=pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Sprite Collision')
all_sprites=pygame.sprite.Group()

sprite1=Sprite(pygame.Color('black'),20,30)
sprite1.rect.x,sprite1.rect.y= random.randint(0,screen_width - sprite1.rect.width), random.randint(0,screen_height - sprite1.rect.height)
all_sprites.add(sprite1)

sprite2=Sprite(pygame.Color('red'),20,30)
sprite2.rect.x,sprite2.rect.y= random.randint(0,screen_width - sprite2.rect.width), random.randint(0,screen_height - sprite2.rect.height)
all_sprites.add(sprite2)

running=True
won = False
clock=pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    if not won:
        keys=pygame.key.get_pressed()
        xchange=ychange=0
        if keys[pygame.K_LEFT]:
            xchange=-mvspeed
        if keys[pygame.K_RIGHT]:
            xchange=mvspeed
        if keys[pygame.K_UP]:
            ychange=-mvspeed
        if keys[pygame.K_DOWN]:
            ychange=mvspeed

        sprite1.move(xchange, ychange)

        if sprite1.rect.colliderect(sprite2.rect):
            all_sprites.remove(sprite1)
            won = True
    screen.blit(bg, (0, 0))
    all_sprites.draw(screen)
    if won:
        text=font.render('You Win!', True, pygame.Color('green'))
        text_rect=text.get_rect(center=(screen_width//2, screen_height//2))
        screen.blit(text, text_rect)

    pygame.display.flip()
    clock.tick(90)

pygame.quit()
