import pygame

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500

display_surface = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption('Adding sprite and background image...')

background_image = pygame.transform.scale(
    pygame.image.load('pngtree-golden-wheat-field-and-sun-autumnal-background-source-file-goosefallautumnalsunwheat-fieldrewardvertical-image_51778.jpg').convert(),
    (SCREEN_WIDTH,SCREEN_HEIGHT))

sprite_image = pygame.transform.scale(
    pygame.image.load('minimalist-8-bit-pixel-art-character-2df3.png').convert_alpha(), (200,200))
sprite_rect = sprite_image.get_rect(center=(SCREEN_WIDTH // 2,
    SCREEN_HEIGHT // 2 - 30))


text = pygame.font.Font(None, 36).render('Hello World ', True,
    pygame.Color('black'))
text_rect = text.get_rect(center =(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110))

def game_loop():
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        display_surface.blit(background_image,(0,0))
        display_surface.blit(sprite_image, sprite_rect)
        display_surface.blit(text,text_rect)

        pygame.display.flip()


        clock.tick(30)

    pygame.quit()

if __name__ == '__main__':
    game_loop()
