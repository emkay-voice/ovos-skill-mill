"""Mill's rules, Emkay's play, and the game by voice in every language."""
import random

import pytest

from conftest import LANGS, words_for
from ovos_skill_mill import engine as E
from ovos_skill_mill.spoken_numbers import words_for as spoken


def test_board_shape():
    assert len(E.POINTS) == 24 and len(E.MILLS) == 16
    assert sorted(len(n) for n in E.NEIGHBOURS.values()) == [2] * 12 + [3] * 8 + [4] * 4
    for p, ns in E.NEIGHBOURS.items():
        assert all(p in E.NEIGHBOURS[q] for q in ns)
    for m in E.MILLS:
        xs = {E.POINTS[p][0] for p in m}
        ys = {E.POINTS[p][1] for p in m}
        assert len(xs) == 1 or len(ys) == 1


def board(white=(), black=()):
    b = [None] * 24
    for p in white:
        b[p - 1] = "w"
    for p in black:
        b[p - 1] = "b"
    return b


def test_mills_and_taking():
    b = board(white=(1, 2), black=(4, 5, 6, 22))
    assert E.makes_mill(b, "w", None, 3)
    assert not E.makes_mill(b, "w", 1, 3)           # moving 1 away breaks it
    assert E.in_mill(b, 5) and not E.in_mill(b, 22)
    assert E.removable(b, "b") == [22]               # not those in a mill ...
    assert E.removable(board(black=(4, 5, 6)), "b") == [4, 5, 6]   # ... unless all are


def test_moving_and_flying():
    hand = {"w": 0, "b": 0}
    b = board(white=(1, 2, 3, 10), black=(22, 23, 24))
    assert (1, 4) not in E.steps(b, hand, "w") and (2, 5) in E.steps(b, hand, "w")
    assert E.flying(b, hand, "b") and (22, 8) in E.steps(b, hand, "b")
    assert E.lost(board(white=(1, 2, 3), black=(4, 5)), hand, "b")


def test_blocked_loses():
    hand = {"w": 0, "b": 0}
    blocked = board(white=(2, 10, 15, 23), black=(1, 3, 22, 24))
    assert E.lost(blocked, hand, "b") and not E.lost(blocked, hand, "w")


def test_emkay_closes_a_mill_and_blocks_one():
    hand = {"w": 0, "b": 0}
    b = board(white=(1, 2, 10, 19, 23), black=(4, 5, 14, 24))
    move = E.choose(b, hand, "b", "normal", seed=1)
    assert move[:2] == (14, 6) and move[2]           # 14 -> 6 closes 4-5-6 and takes a piece
    hand = {"w": 3, "b": 3}
    b = board(white=(1, 2, 16), black=(4, 8, 20))
    move = E.choose(b, hand, "b", "normal", seed=1)
    assert move == (None, 3, None)                   # blocks white's 1-2-3


@pytest.mark.parametrize("level", ["normal", "hard"])
def test_emkay_beats_a_random_player(level):
    for seed in range(3):
        rng = random.Random(seed)
        g = E.new_game(level, seed=seed)
        game = E.Game(g, words_for("en-US"))
        while not g["over"]:
            if g["take"]:
                game.handle(str(rng.choice(E.removable(g["board"], "b"))))
                continue
            frm, to = rng.choice(E.steps(g["board"], g["hand"], "w"))
            game.handle(str(to) if frm is None else f"from {frm} to {to}")
        assert g["over"] == "lost", (level, seed)


def test_a_strong_player_beats_easy_emkay():
    wins = 0
    for seed in range(4):
        g = E.new_game("easy", seed=seed)
        game = E.Game(g, words_for("en-US"))
        while not g["over"]:
            if g["take"]:
                b2 = list(g["board"])
                best = E.choose(g["board"], g["hand"], "w", "normal", seed=seed, budget=0.5)
                game.handle(str(best[2] or E.removable(b2, "b")[0]))
                continue
            frm, to, _ = E.choose(g["board"], g["hand"], "w", "normal", seed=seed + g["moves"], budget=0.5)
            game.handle(str(to) if frm is None else f"from {frm} to {to}")
        wins += g["over"] == "won"
    assert wins >= 3


def test_wrong_moves_are_explained(words):
    g = E.new_game(seed=1)
    game = E.Game(g, words)
    game.handle("5")
    taken = [p for p in E.POINTS if E.at(g["board"], p) == "b"][0]
    assert str(taken) in game.handle(str(taken)) and g["hand"]["w"] == 8
    assert "24" in game.handle("hello") or game.handle("hello")
    g = E.new_game(seed=1)
    g["hand"] = {"w": 0, "b": 0}
    g["board"] = board(white=(1, 2, 10, 11), black=(22, 23, 3, 21))
    game = E.Game(g, words)
    assert "4" in game.handle("from 1 to 4")           # not neighbours
    assert "22" in game.handle("from 22 to 19")        # not yours
    assert "from" in game.handle("1")                  # say from and to


def test_take_after_a_mill(words):
    g = E.new_game(seed=1)
    g["hand"] = {"w": 1, "b": 5}
    g["board"] = board(white=(1, 2), black=(4, 5, 6, 22))
    game = E.Game(g, words)
    game.handle("3")
    assert g["take"]
    assert "mill" in game.handle("5")                  # in a mill: not that one
    game.handle("22")
    assert not g["take"] and E.at(g["board"], 22) is None and g["last"]


@pytest.mark.parametrize("lang", LANGS)
def test_moves_by_voice_in_every_language(lang):
    w = words_for(lang)
    names = spoken(w["lang"])
    g = E.new_game(seed=2)
    game = E.Game(g, w)
    assert game.describe()
    game.handle(names[7][0])
    assert E.at(g["board"], 7) == "w", lang
    g2 = E.new_game(seed=2)
    g2["hand"] = {"w": 0, "b": 0}
    g2["board"] = board(white=(1, 2, 10, 11), black=(22, 23, 24, 21, 20))
    game = E.Game(g2, w)
    game.handle(f"{names[1][0]} {names[4][0]}")
    assert E.at(g2["board"], 1) == "w"                 # not neighbours: nothing moved
    game.handle(f"{names[11][0]} {names[19][0]}")
    assert E.at(g2["board"], 19) == "w", lang
    for key in ("where_mine", "where_yours", "help", "repeat", "status_q"):
        assert game.handle(w[key][0]), (lang, key)
