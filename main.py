import pygame
import sys
import time
from tetris import BOARD_WIDTH, BOARD_HEIGHT, TetrisGame, PIECE_COLORS, PIECE_DELTAS

CELL_SIZE = 30
SIDE_PANEL_WIDTH = 240
WINDOW_WIDTH = BOARD_WIDTH * CELL_SIZE + SIDE_PANEL_WIDTH
WINDOW_HEIGHT = BOARD_HEIGHT * CELL_SIZE
FPS = 60

BACKGROUND_COLOR = (18, 18, 25)
GRID_COLOR = (40, 40, 55)
PANEL_COLOR = (25, 25, 40)
TEXT_COLOR = (235, 235, 240)
OVERLAY_COLOR = (10, 10, 20, 180)

KEY_REPEAT_DELAY = 0.12


class TetrisApp:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Tetris Python Pygame')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('arial', 18)
        self.large_font = pygame.font.SysFont('arial', 36, bold=True)
        self.small_font = pygame.font.SysFont('arial', 14)
        self.game = TetrisGame()
        self.pressed = set()
        self.last_horizontal_time = 0.0

    def run(self):
        while True:
            delta = self.clock.tick(FPS) / 1000.0
            current_time = time.time()
            commands = self.handle_events(current_time)
            self.game.update(current_time, commands)
            self.draw()

    def handle_events(self, current_time):
        commands = {
            'move_left': False,
            'move_right': False,
            'soft_drop': False,
            'rotate': False,
            'rotate_ccw': False,
            'hard_drop': False,
        }
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self.pressed.add(event.key)
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_p:
                    self.toggle_pause()
                if event.key == pygame.K_r:
                    self.game.restart()
                if event.key == pygame.K_SPACE:
                    commands['hard_drop'] = True
                if event.key == pygame.K_UP or event.key == pygame.K_x:
                    commands['rotate'] = True
                if event.key == pygame.K_z:
                    commands['rotate_ccw'] = True
            elif event.type == pygame.KEYUP:
                if event.key in self.pressed:
                    self.pressed.remove(event.key)

        if self.game.state == 'ACTIVE':
            if pygame.K_LEFT in self.pressed:
                if current_time - self.last_horizontal_time > KEY_REPEAT_DELAY:
                    commands['move_left'] = True
                    self.last_horizontal_time = current_time
            elif pygame.K_RIGHT in self.pressed:
                if current_time - self.last_horizontal_time > KEY_REPEAT_DELAY:
                    commands['move_right'] = True
                    self.last_horizontal_time = current_time
            else:
                self.last_horizontal_time = 0.0

            if pygame.K_DOWN in self.pressed:
                commands['soft_drop'] = True

        return commands

    def toggle_pause(self):
        if self.game.state == 'ACTIVE':
            self.game.state = 'PAUSE'
        elif self.game.state == 'PAUSE':
            self.game.state = 'ACTIVE'

    def draw(self):
        self.screen.fill(BACKGROUND_COLOR)
        self.draw_board()
        self.draw_panel()
        if self.game.state == 'PAUSE':
            self.draw_overlay('PAUSA')
        elif self.game.state == 'GAME_OVER':
            self.draw_overlay('GAME OVER')
        pygame.display.flip()

    def draw_board(self):
        board_x = 0
        board_y = 0
        pygame.draw.rect(self.screen, PANEL_COLOR, (board_x, board_y, BOARD_WIDTH * CELL_SIZE, BOARD_HEIGHT * CELL_SIZE))

        for x in range(BOARD_WIDTH):
            for y in range(BOARD_HEIGHT):
                cell_x = board_x + x * CELL_SIZE
                cell_y = board_y + y * CELL_SIZE
                pygame.draw.rect(self.screen, GRID_COLOR, (cell_x, cell_y, CELL_SIZE, CELL_SIZE), 1)
                color = self.game.board.grid[y][x]
                if color:
                    pygame.draw.rect(self.screen, color, (cell_x + 1, cell_y + 1, CELL_SIZE - 2, CELL_SIZE - 2))

        for x, y in self.game.piece.blocks():
            if 0 <= y < BOARD_HEIGHT:
                cell_x = board_x + x * CELL_SIZE
                cell_y = board_y + y * CELL_SIZE
                pygame.draw.rect(self.screen, self.game.piece.color, (cell_x + 1, cell_y + 1, CELL_SIZE - 2, CELL_SIZE - 2))

    def draw_panel(self):
        panel_x = BOARD_WIDTH * CELL_SIZE
        pygame.draw.rect(self.screen, PANEL_COLOR, (panel_x, 0, SIDE_PANEL_WIDTH, WINDOW_HEIGHT))
        padding = 20
        y = 20
        self.draw_text('TETRIS', self.large_font, TEXT_COLOR, panel_x + padding, y)
        y += 50
        self.draw_text(f'Puntuacion: {self.game.score}', self.font, TEXT_COLOR, panel_x + padding, y)
        y += 30
        self.draw_text(f'Nivel: {self.game.level}', self.font, TEXT_COLOR, panel_x + padding, y)
        y += 30
        self.draw_text(f'Líneas: {self.game.lines_cleared}', self.font, TEXT_COLOR, panel_x + padding, y)
        y += 40
        self.draw_text('SIGUIENTE', self.font, TEXT_COLOR, panel_x + padding, y)
        y += 30
        self.draw_next_piece(panel_x + padding, y)
        y += 140
        self.draw_text('Controles', self.font, TEXT_COLOR, panel_x + padding, y)
        y += 30
        self.draw_text('← → : mover', self.small_font, TEXT_COLOR, panel_x + padding, y)
        y += 22
        self.draw_text('↑ / X : rotar', self.small_font, TEXT_COLOR, panel_x + padding, y)
        y += 22
        self.draw_text('Z : rotar CCW', self.small_font, TEXT_COLOR, panel_x + padding, y)
        y += 22
        self.draw_text('↓ : soft drop', self.small_font, TEXT_COLOR, panel_x + padding, y)
        y += 22
        self.draw_text('Espacio : hard drop', self.small_font, TEXT_COLOR, panel_x + padding, y)
        y += 22
        self.draw_text('P : pausar', self.small_font, TEXT_COLOR, panel_x + padding, y)
        y += 22
        self.draw_text('R : reiniciar', self.small_font, TEXT_COLOR, panel_x + padding, y)

    def draw_text(self, text, font, color, x, y):
        surface = font.render(text, True, color)
        self.screen.blit(surface, (x, y))

    def draw_next_piece(self, x, y):
        preview_surface = pygame.Surface((4 * CELL_SIZE, 4 * CELL_SIZE))
        preview_surface.fill((40, 40, 55))
        next_kind = self.game.next_kind
        blocks = []
        if next_kind and next_kind in PIECE_COLORS:
            blocks = PIECE_DELTAS[next_kind][0]
        for dx, dy in blocks:
            rect = pygame.Rect(dx * CELL_SIZE + 2, dy * CELL_SIZE + 2, CELL_SIZE - 4, CELL_SIZE - 4)
            pygame.draw.rect(preview_surface, PIECE_COLORS[next_kind], rect)
        self.screen.blit(preview_surface, (x, y))

    def draw_overlay(self, message):
        overlay = pygame.Surface((BOARD_WIDTH * CELL_SIZE, BOARD_HEIGHT * CELL_SIZE), pygame.SRCALPHA)
        overlay.fill(OVERLAY_COLOR)
        self.screen.blit(overlay, (0, 0))
        text_surface = self.large_font.render(message, True, TEXT_COLOR)
        text_rect = text_surface.get_rect(center=(BOARD_WIDTH * CELL_SIZE // 2, WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(text_surface, text_rect)
        info = 'R: Reiniciar  P: Reanudar' if message == 'PAUSA' else 'R: Reiniciar'
        info_surface = self.font.render(info, True, TEXT_COLOR)
        info_rect = info_surface.get_rect(center=(BOARD_WIDTH * CELL_SIZE // 2, WINDOW_HEIGHT // 2 + 20))
        self.screen.blit(info_surface, info_rect)


if __name__ == '__main__':
    app = TetrisApp()
    app.run()
