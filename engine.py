# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Mill (Nine Men's Morris): the rules and Emkay's play, without speech or pictures.

The 24 points are numbered row by row, as on the screen:

    1 ----------- 2 ----------- 3
    |    4 ------ 5 ------ 6    |
    |    |    7 - 8 - 9    |    |
    10 - 11 - 12      13 - 14 - 15
    |    |   16 - 17 - 18  |    |
    |   19 ------ 20 ----- 21   |
    22 ---------- 23 ---------- 24

Each player has nine pieces. First they are placed, one at a time, on empty
points; then they are moved along a line to a neighbouring empty point. With
three pieces left a player may fly to any empty point. Three in a line is a
mill: the player takes one of the other's pieces - not one in a mill, unless
all are. Fewer than three pieces, or no move, loses. Fifty moves without a
piece taken is a draw.

The game is a plain dict (saved as JSON): board (24 x None/"w"/"b"), turn,
hand {w, b} (pieces still to place), human ("w"), level, take (the human
formed a mill and takes next), quiet (moves since the last piece was
taken), last (Emkay's last move), over (None, "won", "lost", "draw")."""
import random
import time

POINTS = {1: (0, 0), 2: (3, 0), 3: (6, 0), 4: (1, 1), 5: (3, 1), 6: (5, 1), 7: (2, 2), 8: (3, 2), 9: (4, 2),
          10: (0, 3), 11: (1, 3), 12: (2, 3), 13: (4, 3), 14: (5, 3), 15: (6, 3), 16: (2, 4), 17: (3, 4),
          18: (4, 4), 19: (1, 5), 20: (3, 5), 21: (5, 5), 22: (0, 6), 23: (3, 6), 24: (6, 6)}
MILLS = [(1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12), (13, 14, 15), (16, 17, 18), (19, 20, 21), (22, 23, 24),
         (1, 10, 22), (4, 11, 19), (7, 12, 16), (2, 5, 8), (17, 20, 23), (9, 13, 18), (6, 14, 21), (3, 15, 24)]
NEIGHBOURS = {p: set() for p in POINTS}
for _a, _b, _c in MILLS:
    for _x, _y in ((_a, _b), (_b, _c)):
        NEIGHBOURS[_x].add(_y)
        NEIGHBOURS[_y].add(_x)
MILLS_OF = {p: [m for m in MILLS if p in m] for p in POINTS}
LEVELS = {"easy": 1, "normal": 3, "hard": 5}
DRAW_AFTER = 50


def other(side):
    return "b" if side == "w" else "w"


def new_game(level="normal", human="w", seed=None):
    rng = random.Random(seed)
    return {"board": [None] * 24, "turn": "w", "hand": {"w": 9, "b": 9}, "human": human, "level": level,
            "take": False, "quiet": 0, "last": None, "over": None, "seed": rng.randrange(1 << 30), "moves": 0}


# -- the rules, on a light state: (board list, hand dict) -------------------------

def at(board, p):
    return board[p - 1]


def count(board, side):
    return sum(1 for x in board if x == side)


def in_mill(board, p):
    side = at(board, p)
    return side is not None and any(all(at(board, q) == side for q in m) for m in MILLS_OF[p])


def makes_mill(board, side, frm, to):
    """Would side moving frm -> to (frm None: placing) make a mill at to?"""
    for m in MILLS_OF[to]:
        if all(q == to or (at(board, q) == side and q != frm) for q in m):
            return True
    return False


def removable(board, side):
    """The pieces of side that may be taken: not in a mill, unless all are."""
    pieces = [p for p in POINTS if at(board, p) == side]
    free = [p for p in pieces if not in_mill(board, p)]
    return free or pieces


def flying(board, hand, side):
    return hand[side] == 0 and count(board, side) == 3


def steps(board, hand, side):
    """Every (frm, to) for side: frm None while placing."""
    empty = [p for p in POINTS if at(board, p) is None]
    if hand[side] > 0:
        return [(None, p) for p in empty]
    mine = [p for p in POINTS if at(board, p) == side]
    if flying(board, hand, side):
        return [(f, t) for f in mine for t in empty]
    return [(f, t) for f in mine for t in sorted(NEIGHBOURS[f]) if at(board, t) is None]


def moves(board, hand, side):
    """Every whole move (frm, to, take) - take is the piece taken after a mill."""
    out = []
    for frm, to in steps(board, hand, side):
        if makes_mill(board, side, frm, to):
            after = apply(board, hand, side, (frm, to, None))[0]
            out += [(frm, to, t) for t in removable(after, other(side))]
        else:
            out.append((frm, to, None))
    return out


def apply(board, hand, side, move):
    frm, to, take = move
    board = list(board)
    hand = dict(hand)
    if frm is None:
        hand[side] -= 1
    else:
        board[frm - 1] = None
    board[to - 1] = side
    if take:
        board[take - 1] = None
    return board, hand


def lost(board, hand, side):
    """side has lost: fewer than three pieces (after placing), or cannot move."""
    if hand[side] == 0 and count(board, side) < 3:
        return True
    return not steps(board, hand, side)


# -- Emkay's play --------------------------------------------------------------------

def _evaluate(board, hand, side):
    opp = other(side)
    score = 40 * ((count(board, side) + hand[side]) - (count(board, opp) + hand[opp]))
    for m in MILLS:
        mine = sum(1 for q in m if at(board, q) == side)
        theirs = sum(1 for q in m if at(board, q) == opp)
        if mine == 3:
            score += 6
        elif theirs == 3:
            score -= 6
        elif mine == 2 and theirs == 0:
            score += 4
        elif theirs == 2 and mine == 0:
            score -= 4
    if hand[side] == 0 and hand[opp] == 0:
        score += len(steps(board, hand, side)) - len(steps(board, hand, opp))
    return score


def _search(board, hand, side, me, depth, alpha, beta, deadline):
    if lost(board, hand, side):
        return (-10000 - depth) if side == me else (10000 + depth)
    if depth == 0 or time.time() > deadline:
        return _evaluate(board, hand, me)
    options = moves(board, hand, side)
    options.sort(key=lambda m: m[2] is None)            # taking a piece first
    if side == me:
        best = -10 ** 9
        for m in options:
            b2, h2 = apply(board, hand, side, m)
            best = max(best, _search(b2, h2, other(side), me, depth - 1, alpha, beta, deadline))
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best
    best = 10 ** 9
    for m in options:
        b2, h2 = apply(board, hand, side, m)
        best = min(best, _search(b2, h2, other(side), me, depth - 1, alpha, beta, deadline))
        beta = min(beta, best)
        if alpha >= beta:
            break
    return best


def choose(board, hand, side, level="normal", seed=0, budget=2.5):
    """Emkay's move: the best it finds within its level (and the time budget)."""
    rng = random.Random(seed)
    options = moves(board, hand, side)
    rng.shuffle(options)
    if level == "easy":
        taking = [m for m in options if m[2]]
        return (taking or options)[0] if rng.random() < 0.7 else options[0]
    deadline = time.time() + budget
    best_move, max_depth = options[0], LEVELS.get(level, 3)
    for depth in range(1, max_depth + 1):
        scored = []
        for m in options:
            b2, h2 = apply(board, hand, side, m)
            scored.append((_search(b2, h2, other(side), side, depth - 1, -10 ** 9, 10 ** 9, deadline), m))
            if time.time() > deadline:
                break
        if time.time() > deadline and depth > 1:
            break
        best = max(s for s, _ in scored)
        best_move = rng.choice([m for s, m in scored if s == best])
        options = [m for _, m in sorted(scored, key=lambda x: -x[0])] + options[len(scored):]
    return best_move


# -- the game by voice ---------------------------------------------------------------

class Game:
    """A game and the words of the language it is played in."""

    def __init__(self, g, words):
        self.g = g
        self.words = words

    def say(self, key, **values):
        text = self.words["say"][key]
        if isinstance(text, list):
            text = random.Random(self.g["moves"]).choice(text)
        return text.format(**values)

    def _said(self, utterance, key):
        from .spoken_numbers import _normalize
        said = f" {_normalize(utterance)} "
        return any(f" {_normalize(w)} " in said for w in self.words.get(key, []))

    def numbers(self, utterance):
        from .spoken_numbers import numbers_in
        return [n for n in numbers_in(utterance, self.words.get("lang", "en"), top=24) if 1 <= n <= 24]

    def listing(self, points):
        points = [str(p) for p in points]
        if not points:
            return self.say("none")
        if len(points) == 1:
            return points[0]
        return self.say("list", items=", ".join(points[:-1]), last=points[-1])

    # -- telling ----------------------------------------------------------------------

    @property
    def human(self):
        return self.g["human"]

    @property
    def emkay(self):
        return other(self.g["human"])

    def prompt(self):
        g = self.g
        if g["take"]:
            return self.say("you_mill")
        if g["hand"][self.human] > 0:
            return self.say("your_place", hand=g["hand"][self.human])
        if flying(g["board"], g["hand"], self.human):
            return self.say("your_fly")
        return self.say("your_move")

    def describe(self):
        g = self.g
        if g["moves"] == 0:
            return self.say("rules") + " " + self.prompt()
        text = self.status()
        if g["last"]:
            text = self._move_text(g["last"]) + " " + text
        return text + " " + self.prompt()

    def status(self):
        g = self.g
        return self.say("status", you=count(g["board"], self.human) + g["hand"][self.human],
                        me=count(g["board"], self.emkay) + g["hand"][self.emkay])

    def _move_text(self, move):
        frm, to, take = move
        text = self.say("i_place", to=to) if frm is None else self.say("i_move", frm=frm, to=to)
        if take:
            text += " " + self.say("i_take", take=take)
        return text

    # -- a turn ---------------------------------------------------------------------------

    def handle(self, utterance):
        g = self.g
        if self._said(utterance, "help"):
            return self.say("help")
        if self._said(utterance, "where_mine"):
            return self.say("yours_are", points=self.listing([p for p in POINTS if at(g["board"], p) == self.human]))
        if self._said(utterance, "where_yours"):
            return self.say("mine_are", points=self.listing([p for p in POINTS if at(g["board"], p) == self.emkay]))
        if self._said(utterance, "repeat"):
            return (self._move_text(g["last"]) + " " if g["last"] else "") + self.prompt()
        if self._said(utterance, "status_q"):
            return self.status() + " " + self.prompt()
        numbers = self.numbers(utterance)
        if g["take"]:
            return self._take(numbers)
        if g["hand"][self.human] > 0:
            return self._place(numbers)
        return self._move(numbers)

    def _take(self, numbers):
        g = self.g
        if not numbers:
            return self.say("you_mill")
        p = numbers[-1]
        if at(g["board"], p) != self.emkay:
            return self.say("not_mine", p=p) + " " + self.say("you_mill")
        if p not in removable(g["board"], self.emkay):
            return self.say("cannot_take_mill", p=p)
        g["board"][p - 1] = None
        g["take"] = False
        g["quiet"] = 0
        return self.say("you_took", p=p) + " " + self._after_human()

    def _place(self, numbers):
        g = self.g
        if not numbers:
            return self.say("say_point")
        p = numbers[-1]
        if at(g["board"], p) is not None:
            return self.say("not_empty", p=p)
        mill = makes_mill(g["board"], self.human, None, p)
        g["board"], g["hand"] = apply(g["board"], g["hand"], self.human, (None, p, None))
        return self._after_step(mill)

    def _move(self, numbers):
        g = self.g
        if len(numbers) < 2:
            return self.say("say_from_to")
        frm, to = numbers[-2], numbers[-1]
        if at(g["board"], frm) != self.human:
            return self.say("not_yours", p=frm)
        if at(g["board"], to) is not None:
            return self.say("not_empty", p=to)
        if not flying(g["board"], g["hand"], self.human) and to not in NEIGHBOURS[frm]:
            return self.say("not_neighbour", frm=frm, to=to)
        mill = makes_mill(g["board"], self.human, frm, to)
        g["board"], g["hand"] = apply(g["board"], g["hand"], self.human, (frm, to, None))
        return self._after_step(mill)

    def _after_step(self, mill):
        g = self.g
        g["moves"] += 1
        if mill:
            g["take"] = True
            return self.say("you_mill")
        if g["hand"]["w"] == 0 and g["hand"]["b"] == 0:
            g["quiet"] += 1
        return self._after_human()

    def _after_human(self):
        """The human has moved: Emkay's turn (or the end)."""
        g = self.g
        if lost(g["board"], g["hand"], self.emkay):
            g["over"] = "won"
            return self.say("won")
        if g["quiet"] >= DRAW_AFTER:
            g["over"] = "draw"
            return self.say("draw")
        move = choose(g["board"], g["hand"], self.emkay, g["level"], seed=g["seed"] + g["moves"])
        g["board"], g["hand"] = apply(g["board"], g["hand"], self.emkay, move)
        g["last"] = list(move)
        g["moves"] += 1
        if move[2]:
            g["quiet"] = 0
        elif g["hand"]["w"] == 0 and g["hand"]["b"] == 0:
            g["quiet"] += 1
        text = self._move_text(move)
        if lost(g["board"], g["hand"], self.human):
            g["over"] = "lost"
            return text + " " + self.say("lost")
        if g["quiet"] >= DRAW_AFTER:
            g["over"] = "draw"
            return text + " " + self.say("draw")
        if flying(g["board"], g["hand"], self.human) and move[2]:
            text += " " + self.say("you_can_fly")
        return text + " " + self.prompt()
