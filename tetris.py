import random

BOARD_WIDTH = 10
BOARD_HEIGHT = 20

PIECE_COLORS = {
    'I': (80, 227, 230),
    'O': (235, 215, 60),
    'T': (170, 0, 170),
    'S': (80, 220, 100),
    'Z': (220, 50, 50),
    'J': (70, 70, 255),
    'L': (255, 160, 70),
}

PIECE_DELTAS = {
    'I': [
        [(0, 1), (1, 1), (2, 1), (3, 1)],
        [(2, 0), (2, 1), (2, 2), (2, 3)],
        [(0, 2), (1, 2), (2, 2), (3, 2)],
        [(1, 0), (1, 1), (1, 2), (1, 3)],
    ],
    'O': [
        [(1, 0), (2, 0), (1, 1), (2, 1)],
    ] * 4,
    'T': [
        [(1, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (1, 1), (2, 1), (1, 2)],
        [(0, 1), (1, 1), (2, 1), (1, 2)],
        [(1, 0), (0, 1), (1, 1), (1, 2)],
    ],
    'S': [
        [(1, 0), (2, 0), (0, 1), (1, 1)],
        [(1, 0), (1, 1), (2, 1), (2, 2)],
        [(1, 1), (2, 1), (0, 2), (1, 2)],
        [(0, 0), (0, 1), (1, 1), (1, 2)],
    ],
    'Z': [
        [(0, 0), (1, 0), (1, 1), (2, 1)],
        [(2, 0), (1, 1), (2, 1), (1, 2)],
        [(0, 1), (1, 1), (1, 2), (2, 2)],
        [(1, 0), (0, 1), (1, 1), (0, 2)],
    ],
    'J': [
        [(0, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (2, 0), (1, 1), (1, 2)],
        [(0, 1), (1, 1), (2, 1), (2, 2)],
        [(1, 0), (1, 1), (0, 2), (1, 2)],
    ],
    'L': [
        [(2, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (1, 1), (1, 2), (2, 2)],
        [(0, 1), (1, 1), (2, 1), (0, 2)],
        [(0, 0), (1, 0), (1, 1), (1, 2)],
    ],
}

LOCK_DELAY = 0.5
LINES_PER_LEVEL = 10
SCORE_TABLE = {1: 100, 2: 300, 3: 500, 4: 800}


def make_empty_grid():
    return [[None for _ in range(BOARD_WIDTH)] for _ in range(BOARD_HEIGHT)]


class Tetromino:
    def __init__(self, kind, x, y):
        self.kind = kind
        self.rotation = 0
        self.x = x
        self.y = y
        self.color = PIECE_COLORS[kind]
        self.shape = PIECE_DELTAS[kind]

    def blocks(self, rotation=None, x=None, y=None):
        rotation_index = self.rotation if rotation is None else rotation
        origin_x = self.x if x is None else x
        origin_y = self.y if y is None else y
        return [(origin_x + dx, origin_y + dy) for dx, dy in self.shape[rotation_index]]

    def rotated_blocks(self, clockwise=True):
        new_rotation = (self.rotation + (1 if clockwise else -1)) % len(self.shape)
        return self.blocks(rotation=new_rotation)

    def rotate(self, clockwise=True):
        self.rotation = (self.rotation + (1 if clockwise else -1)) % len(self.shape)


class PieceBag:
    def __init__(self):
        self.queue = []
        self.refill()

    def refill(self):
        bag = list(PIECE_DELTAS.keys())
        random.shuffle(bag)
        self.queue.extend(bag)

    def next(self):
        if len(self.queue) < 2:
            self.refill()
        return self.queue.pop(0)

    def preview(self):
        if len(self.queue) < 2:
            self.refill()
        return self.queue[0]


class Board:
    def __init__(self):
        self.grid = make_empty_grid()

    def is_inside(self, x, y):
        return 0 <= x < BOARD_WIDTH and 0 <= y < BOARD_HEIGHT

    def is_empty(self, x, y):
        if not self.is_inside(x, y):
            return False
        return self.grid[y][x] is None

    def can_place(self, blocks):
        for x, y in blocks:
            if x < 0 or x >= BOARD_WIDTH or y >= BOARD_HEIGHT:
                return False
            if y >= 0 and self.grid[y][x] is not None:
                return False
        return True

    def lock_piece(self, piece):
        for x, y in piece.blocks():
            if 0 <= y < BOARD_HEIGHT:
                self.grid[y][x] = piece.color

    def clear_complete_lines(self):
        completed = [row for row in self.grid if all(cell is not None for cell in row)]
        lines_removed = len(completed)
        if lines_removed == 0:
            return 0
        remaining = [row for row in self.grid if any(cell is None for cell in row)]
        self.grid = [[None for _ in range(BOARD_WIDTH)] for _ in range(lines_removed)] + remaining
        return lines_removed

    def is_overflowed(self):
        return any(cell is not None for cell in self.grid[0])


class TetrisGame:
    def __init__(self):
        self.board = Board()
        self.bag = PieceBag()
        self.next_kind = self.bag.next()
        self.piece = self.spawn_piece()
        self.score = 0
        self.level = 0
        self.lines_cleared = 0
        self.state = 'ACTIVE'
        self.lock_timer = None
        self.last_drop_time = 0.0
        self.last_move_time = 0.0
        self.last_soft_drop_time = 0.0
        self.soft_drop_active = False
        self.hard_drop_active = False
        self.last_update_time = 0.0

    def spawn_piece(self):
        kind = self.next_kind
        self.next_kind = self.bag.next()
        x = 3
        y = -1
        piece = Tetromino(kind, x, y)
        if not self.board.can_place(piece.blocks()):
            self.state = 'GAME_OVER'
        return piece

    def get_drop_interval(self):
        base = max(0.12, 1.0 - self.level * 0.08)
        return base if not self.soft_drop_active else 0.05

    def update_level(self):
        new_level = self.lines_cleared // LINES_PER_LEVEL
        if new_level != self.level:
            self.level = new_level

    def can_move(self, dx, dy):
        blocks = self.piece.blocks(x=self.piece.x + dx, y=self.piece.y + dy)
        return self.board.can_place(blocks)

    def move(self, dx, dy):
        if self.can_move(dx, dy):
            self.piece.x += dx
            self.piece.y += dy
            self.reset_lock_timer()
            return True
        return False

    def rotate(self, clockwise=True):
        rotation_positions = [(0, 0), (-1, 0), (1, 0), (-2, 0), (2, 0)]
        for dx, dy in rotation_positions:
            blocks = [(x + dx, y + dy) for x, y in self.piece.rotated_blocks(clockwise)]
            if self.board.can_place(blocks):
                self.piece.x += dx
                self.piece.y += dy
                self.piece.rotate(clockwise)
                self.reset_lock_timer()
                return True
        return False

    def reset_lock_timer(self):
        self.lock_timer = None

    def hard_drop(self):
        while self.can_move(0, 1):
            self.piece.y += 1
        self.lock_piece()

    def lock_piece(self):
        self.board.lock_piece(self.piece)
        lines = self.board.clear_complete_lines()
        if lines > 0:
            self.add_score(lines)
            self.lines_cleared += lines
            self.update_level()
        self.piece = self.spawn_piece()
        self.lock_timer = None

    def add_score(self, lines):
        self.score += SCORE_TABLE.get(lines, 0) * (self.level + 1)

    def update(self, current_time, commands):
        if self.state != 'ACTIVE':
            return

        if commands.get('move_left') and current_time - self.last_move_time > 0.12:
            if self.move(-1, 0):
                self.last_move_time = current_time
        if commands.get('move_right') and current_time - self.last_move_time > 0.12:
            if self.move(1, 0):
                self.last_move_time = current_time
        if commands.get('soft_drop'):
            self.soft_drop_active = True
        else:
            self.soft_drop_active = False

        if commands.get('rotate'):
            self.rotate(clockwise=True)
        if commands.get('rotate_ccw'):
            self.rotate(clockwise=False)
        if commands.get('hard_drop'):
            self.hard_drop()
            self.last_drop_time = current_time
            return

        drop_interval = self.get_drop_interval()
        if current_time - self.last_drop_time >= drop_interval:
            if self.can_move(0, 1):
                self.piece.y += 1
                self.last_drop_time = current_time
                self.lock_timer = None
            else:
                if self.lock_timer is None:
                    self.lock_timer = current_time
                elif current_time - self.lock_timer >= LOCK_DELAY:
                    self.lock_piece()
                    self.last_drop_time = current_time
                    if self.state != 'GAME_OVER':
                        self.last_drop_time = current_time

    def get_state_snapshot(self):
        return {
            'board': [row[:] for row in self.board.grid],
            'piece': self.piece,
            'next_kind': self.next_kind,
            'score': self.score,
            'level': self.level,
            'lines_cleared': self.lines_cleared,
            'state': self.state,
        }

    def restart(self):
        self.__init__()
