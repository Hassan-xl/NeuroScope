import pygame
import math
from .styles import *

class Neuron:
    def __init__(self, nid, pos, state="active"):
        self.id = nid
        self.pos = pos
        self.state = state

    def draw(self, screen, font, selected=False, hovered=False, glow_phase=0):
        # State color
        base_color = {
            "active": GREEN,
            "slow": YELLOW,
            "broken": RED
        }.get(self.state, WHITE)

        glow_strength = 2 + math.sin(glow_phase / 10) * 2 if selected or hovered else 0

        # Aura glow (extra for slow neurons)
        if selected or hovered:
            aura_color = CYAN if self.state != "slow" else (180, 240, 255)
            pygame.draw.circle(screen, aura_color, self.pos, NEURON_RADIUS + 10, 2)

        if glow_strength > 0:
            pygame.draw.circle(screen, base_color, self.pos, NEURON_RADIUS + 5, int(glow_strength))

        # Draw neuron body
        pygame.draw.circle(screen, base_color, self.pos, NEURON_RADIUS)

        # Label
        label = font.render(self.id, True, BLACK)
        rect = label.get_rect(center=self.pos)
        screen.blit(label, rect)
