import pygame
import numpy as np
import sounddevice as sd

levels = np.zeros(50)

def callback(indata, frames, time, status):
    global levels
    levels = np.abs(np.fft.rfft(indata[:, 0]))[:50]

stream = sd.InputStream(callback=callback, samplerate=44100, channels=1, blocksize=2048)
stream.start()

pygame.init()
screen = pygame.display.set_mode((600, 300))
pygame.display.set_caption("Visualizer")
clock=pygame.time.Clock()

while not pygame.event.peek(pygame.QUIT):
    screen.fill((10, 10, 15))
    for n, level in enumerate(levels):
        h = int(min(np.log10(level + 1) * 100, 300))
        pygame.draw.rect(screen, (100, 120, 255), (n * 12, 300 - h, 10, h))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()