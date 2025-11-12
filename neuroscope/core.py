import pygame
import math
import random
from .styles import *
from .neuron import Neuron
from .connection import Connection

class NeuroScope:
    def __init__(self, neurons, connections):
        pygame.init()
        self.neurons = {n.id: n for n in neurons}
        self.connections = connections

        self.WIDTH, self.HEIGHT = 1200, 700
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("NeuroScope X - Visualizer")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Consolas", 18)

        self.selected = None
        self.running = True
        self.bg_shift = 0
        self.hue = 0  # For rainbow pulse
        self.glow_phase = 0  # Breathing glow effect
        self.shake_timer = 0

    def get_hovered(self, mouse):
        for n in self.neurons.values():
            dx = n.pos[0] - mouse[0]
            dy = n.pos[1] - mouse[1]
            if math.hypot(dx, dy) <= NEURON_RADIUS + 10:
                return n
        return None

    def draw_tooltip(self, text, pos):
        tip = self.font.render(text, True, WHITE)
        bg = pygame.Surface((tip.get_width() + 20, tip.get_height() + 10), pygame.SRCALPHA)
        pygame.draw.rect(bg, (30, 30, 50, 230), bg.get_rect(), border_radius=6)
        self.screen.blit(bg, (pos[0] + 15, pos[1]))
        self.screen.blit(tip, (pos[0] + 25, pos[1] + 5))

    def draw_animated_bg(self):
        self.bg_shift += 1
        for i in range(0, self.WIDTH + self.HEIGHT, 40):
            offset = (i + self.bg_shift * 2) % (self.WIDTH + self.HEIGHT)
            start = (0, offset)
            end = (offset, 0)
            pygame.draw.line(self.screen, (12, 12, 24), start, end, 1)

    def hsv_to_rgb(self, h):
        color = pygame.Color(0)
        color.hsva = (h % 360, 100, 100, 100)
        return color.r, color.g, color.b

    def run(self):
        while self.running:
            self.screen.fill(BLACK)
            self.draw_animated_bg()
            mouse = pygame.mouse.get_pos()

            self.hue = (self.hue + 1) % 360
            self.glow_phase = (self.glow_phase + 1) % 120

            # 🌀 Shake if broken neuron was clicked
            offset_x = random.randint(-4, 4) if self.shake_timer > 0 else 0
            offset_y = random.randint(-4, 4) if self.shake_timer > 0 else 0
            if self.shake_timer > 0:
                self.shake_timer -= 1

            shake_surface = pygame.Surface((self.WIDTH, self.HEIGHT))
            shake_surface.blit(self.screen, (0, 0))

            # 🌈 Rainbow pulse color
            pulse_color = self.hsv_to_rgb(self.hue)

            # 🔗 Draw connections
            for conn in self.connections:
                conn.draw(self.screen, self.neurons,
                          highlight=(self.selected and conn.src_id == self.selected.id),
                          pulse_color=pulse_color)

            # ⚡ Data pulse (if selected)
            if self.selected:
                n = self.neurons[self.selected.id]
                if n.state != "broken":
                    for conn in self.connections:
                        if conn.src_id == self.selected.id:
                            conn.draw_pulse(self.screen, self.neurons, slow=(n.state == "slow"))

            # 🧠 Draw neurons
            hovered = self.get_hovered(mouse)
            for n in self.neurons.values():
                n.draw(self.screen, self.font,
                       selected=(n == self.selected),
                       hovered=(n == hovered),
                       glow_phase=self.glow_phase)

            if hovered:
                self.draw_tooltip(f"{hovered.id}: {hovered.state.upper()}", mouse)

            # 🔁 Events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    n = self.get_hovered(mouse)
                    if n:
                        self.selected = n
                        if n.state == "broken":
                            self.shake_timer = 12

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
