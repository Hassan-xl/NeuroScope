import pygame
from .styles import CYAN, WHITE

class Connection:
    def __init__(self, src_id, dest_id, weight):
        self.src_id = src_id
        self.dest_id = dest_id
        self.weight = weight

    def draw(self, screen, neurons, highlight=False, pulse_color=CYAN):
        src = neurons[self.src_id].pos
        dest = neurons[self.dest_id].pos
        color = pulse_color if highlight else WHITE
        pygame.draw.line(screen, color, src, dest, 3)

    def draw_pulse(self, screen, neurons, slow=False):
        src = neurons[self.src_id].pos
        dest = neurons[self.dest_id].pos
        color = CYAN

        segments = 6 if not slow else 4            # Fewer dots for slow
        speed = 1000 if not slow else 1600          # Slower overall movement
        time_factor = (pygame.time.get_ticks() % speed) / speed

        for i in range(segments):
            t = (i / segments + time_factor) % 1.0
            dot_x = int(src[0] * (1 - t) + dest[0] * t)
            dot_y = int(src[1] * (1 - t) + dest[1] * t)
            pygame.draw.circle(screen, color, (dot_x, dot_y), 5)
